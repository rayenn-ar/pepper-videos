#!/usr/bin/env python3
"""Pepper, 100 % modèles libres : images (FLUX.2 klein 4B) puis mouvement (Wan 2.2 I2V 14B).

Marche dans un carnet Google Colab gratuit (carte T4), sans interface web et sans tunnel.
Tout est en Apache 2.0 (modèles) ; RIFE est en MIT. Chaque étape lourde tourne dans son
propre processus : quand elle finit, toute la mémoire est rendue.

  python pepper_libre.py installer            une fois par session (moteur, sans les modèles)
  python pepper_libre.py images  plan.json    les images de début et de fin
  python pepper_libre.py clips   plan.json    un clip par plan, reprend là où il s'est arrêté
  python pepper_libre.py finir   plan.json    agrandit en 1080x1920 et met bout à bout
"""
import gc
import json
import os
import subprocess
import sys
import time
import urllib.request

RACINE = os.environ.get("PEPPER_RACINE", "/content/pepper")
MOTEUR = os.path.join(RACINE, "ComfyUI")
SORTIE = os.path.join(RACINE, "sortie")
MODELES = os.path.join(MOTEUR, "models")
# Versions figées : une mise à jour ailleurs ne casse pas le carnet.
V_MOTEUR = "b4856d12a93d5521c5722d80b903a47550947e9a"
V_GGUF = "6ea2651e7df66d7585f6ffee804b20e92fb38b8a"

KLEIN = "Comfy-Org/Flux-2-Klein-4B"
WAN = "Comfy-Org/Wan_2.2_ComfyUI_Repackaged"
WAN_Q = "QuantStack/Wan2.2-I2V-A14B-GGUF"
FICHIERS = {
    "images": [
        (KLEIN, "split_files/diffusion_models/flux-2-klein-4b.safetensors", "diffusion_models"),
        (KLEIN, "split_files/text_encoders/qwen_3_4b_fp4_flux2.safetensors", "text_encoders"),
        (KLEIN, "split_files/vae/flux2-vae.safetensors", "vae"),
    ],
    "clips": [
        (WAN_Q, "HighNoise/Wan2.2-I2V-A14B-HighNoise-Q4_K_M.gguf", "diffusion_models"),
        (WAN_Q, "LowNoise/Wan2.2-I2V-A14B-LowNoise-Q4_K_M.gguf", "diffusion_models"),
        (WAN, "split_files/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors", "loras"),
        (WAN, "split_files/loras/wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors", "loras"),
        (WAN, "split_files/vae/wan_2.1_vae.safetensors", "vae"),
        (WAN, "split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors", "text_encoders"),
        ("Comfy-Org/Frame-Interpolation", "frame_interpolation/rife_v4.26.safetensors", "frame_interpolation"),
    ],
}

# Toujours ajouté aux images : c'est ce qui garde le même Pepper et le même style partout.
PEPPER = (
    "The kitten is exactly the same character as in the reference image: a small blue-grey plush "
    "kitten with three dark stripes on the forehead, big round amber eyes, white muzzle and white paws, a red "
    "knitted scarf. His two ears are different, exactly as in the reference: the ear on the left side of the "
    "picture stands up in a point with a pink inside; the ear on the right side of the picture is a floppy ear, "
    "bent over in the middle like a puppy's ear, its tip hanging down beside his head, no pink inside visible. "
    "One single fluffy striped tail. If his mouth is open, only a small pink tongue shows, no teeth, no fangs. "
)
STYLE = (
    "Finish of a big-studio 3D animated feature film: soft detailed fur with visible strands, subsurface "
    "light in the ears, expressive glossy eyes, physically based materials, cinematic lighting, shallow "
    "depth of field, rich but natural colours. Vertical composition. No text, no letters, no logo."
)
REFUS = (
    "text, watermark, logo, blurry, low quality, static, frozen, deformed, extra limbs, extra tail, extra "
    "ears, extra animals, human, melting shapes, flicker, jump cut, scene change, fast camera shake"
)


def cmd(*a, **k):
    subprocess.run(a, check=True, **k)


def installer():
    os.makedirs(SORTIE, exist_ok=True)
    for url, version, ou in [
        ("https://github.com/comfyanonymous/ComfyUI", V_MOTEUR, MOTEUR),
        ("https://github.com/city96/ComfyUI-GGUF", V_GGUF, os.path.join(MOTEUR, "custom_nodes", "gguf_nodes")),
    ]:
        if os.path.exists(os.path.join(ou, ".git", "pepper_ok")):
            continue
        os.makedirs(ou, exist_ok=True)
        cmd("git", "init", "-q", ou)
        cmd("git", "-C", ou, "fetch", "-q", "--depth", "1", url, version)
        cmd("git", "-C", ou, "checkout", "-q", "-f", "FETCH_HEAD")
        open(os.path.join(ou, ".git", "pepper_ok"), "w").close()
    # On ne touche pas à torch, déjà réglé pour la carte de Colab.
    cmd(sys.executable, "-m", "pip", "install", "-q", "torchsde", "einops", "av>=17.1.0", "comfy-aimdo==0.6.2",
        "comfy-kitchen==0.2.45", "simpleeval>=1.0.0", "blake3", "gguf>=0.13.0", "spandrel", "alembic",
        "pydantic-settings", "sentencepiece", "safetensors>=0.4.2", "huggingface_hub")
    print("Moteur prêt.")


def telecharger(groupe):
    from huggingface_hub import hf_hub_download
    for depot, fichier, dossier in FICHIERS[groupe]:
        but = os.path.join(MODELES, dossier, os.path.basename(fichier))
        if os.path.exists(but):
            continue
        t = time.time()
        os.makedirs(os.path.dirname(but), exist_ok=True)
        vrai = hf_hub_download(depot, fichier, local_dir=os.path.join(RACINE, "tele", depot.replace("/", "_")))
        os.replace(vrai, but)
        print(f"  {os.path.basename(but)} : {os.path.getsize(but)/1e9:.1f} Go en {time.time()-t:.0f} s", flush=True)


def moteur():
    """Charge les briques du moteur dans ce processus. Aucun serveur, aucune page web."""
    os.chdir(MOTEUR)
    sys.path.insert(0, MOTEUR)
    sys.argv = ["pepper"] + (["--cpu"] if os.environ.get("PEPPER_CPU") else [])
    import comfy.options
    comfy.options.enable_args_parsing()
    import comfy.model_management  # noqa: F401
    import nodes
    return nodes


def vider():
    import torch
    import comfy.model_management as mm
    mm.unload_all_models()
    gc.collect()
    mm.soft_empty_cache()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()


def lire_image(source, largeur=None, hauteur=None):
    """Fichier ou adresse web -> image du moteur, recadrée au centre si une taille est donnée."""
    import io
    import numpy as np
    import torch
    from PIL import Image, ImageOps
    if source.startswith("http"):
        source = io.BytesIO(urllib.request.urlopen(source, timeout=60).read())
    im = ImageOps.exif_transpose(Image.open(source)).convert("RGB")
    if largeur:
        im = ImageOps.fit(im, (largeur, hauteur), Image.LANCZOS)
    return torch.from_numpy(np.asarray(im).astype("float32") / 255.0)[None]


def ecrire_image(t, chemin):
    import numpy as np
    from PIL import Image
    a = (t[0].cpu().numpy().clip(0, 1) * 255).round().astype("uint8")
    Image.fromarray(np.ascontiguousarray(a)).save(chemin)


def r(sortie, i=0):
    """Résultat i d'une brique, ancienne (tuple) ou nouvelle (NodeOutput)."""
    return (sortie.result if hasattr(sortie, "result") else sortie)[i]


def images(plan):
    telecharger("images")
    nodes = moteur()
    import torch
    from comfy_extras import nodes_custom_sampler as s, nodes_edit_model as e, nodes_flux as f
    L, H = plan.get("image", [768, 1344])
    travaux = [i for i in plan["images"] if i.get("refaire") or not os.path.exists(f"{SORTIE}/{i['nom']}.png")]
    if not travaux:
        return print("Toutes les images sont déjà faites.")
    with torch.inference_mode():
        clip = nodes.CLIPLoader().load_clip("qwen_3_4b_fp4_flux2.safetensors", "flux2")[0]
        textes = {}
        for i in travaux:
            t = i["texte"] + " " + (PEPPER if i.get("pepper", True) else "") + STYLE
            textes[i["nom"]] = nodes.CLIPTextEncode().encode(clip, t)[0]
        del clip
        vider()
        vae = nodes.VAELoader().load_vae("flux2-vae.safetensors")[0]
        modele = nodes.UNETLoader().load_unet("flux-2-klein-4b.safetensors", "default")[0]
        for i in travaux:
            t0 = time.time()
            pos = textes[i["nom"]]
            neg = nodes.ConditioningZeroOut().zero_out(pos)[0]
            for ref in i.get("references", []):
                if not ref.startswith("http") and not os.path.exists(ref):
                    ref = f"{SORTIE}/{ref}.png"
                lat = nodes.VAEEncode().encode(vae, lire_image(ref, L, H))[0]
                pos = r(e.ReferenceLatent.execute(pos, lat))
                neg = r(e.ReferenceLatent.execute(neg, lat))
            guide = r(s.CFGGuider.execute(modele, pos, neg, 1.0))
            sigmas = r(f.Flux2Scheduler.execute(i.get("pas", 4), L, H))
            bruit = r(s.RandomNoise.execute(i.get("graine", 7)))
            ech = r(s.KSamplerSelect.execute("euler"))
            vide = r(f.EmptyFlux2LatentImage.execute(L, H, 1))
            lat = r(s.SamplerCustomAdvanced.execute(bruit, guide, ech, sigmas, vide))
            ecrire_image(nodes.VAEDecode().decode(vae, lat)[0], f"{SORTIE}/{i['nom']}.png")
            print(f"IMAGE {i['nom']} : {time.time()-t0:.0f} s", flush=True)


def charger_gguf():
    import importlib.util
    d = os.path.join(MOTEUR, "custom_nodes", "gguf_nodes")
    spec = importlib.util.spec_from_file_location("gguf_nodes", os.path.join(d, "__init__.py"),
                                                  submodule_search_locations=[d])
    m = importlib.util.module_from_spec(spec)
    sys.modules["gguf_nodes"] = m
    spec.loader.exec_module(m)
    return sys.modules["gguf_nodes.nodes"]


def clips(plan):
    telecharger("clips")
    nodes = moteur()
    import torch
    g = charger_gguf()
    from comfy_extras import nodes_wan as w, nodes_model_advanced as a, nodes_frame_interpolation as fi
    L, H = plan.get("clip", [480, 832])
    travaux = [c for c in plan["clips"] if c.get("refaire") or not os.path.exists(f"{SORTIE}/{c['nom']}.mp4")]
    if not travaux:
        return print("Tous les clips sont déjà faits.")
    with torch.inference_mode():
        clip = nodes.CLIPLoader().load_clip("umt5_xxl_fp8_e4m3fn_scaled.safetensors", "wan")[0]
        non = nodes.CLIPTextEncode().encode(clip, REFUS)[0]
        textes = {c["nom"]: nodes.CLIPTextEncode().encode(clip, c["texte"])[0] for c in travaux}
        del clip
        vider()
        for c in travaux:
            t0 = time.time()
            n = int(round(c.get("secondes", 3) * 16 / 4)) * 4 + 1
            pas, coupe = c.get("pas", 4), c.get("pas", 4) // 2
            vae = nodes.VAELoader().load_vae("wan_2.1_vae.safetensors")[0]
            chemin = lambda x: x if x.startswith("http") or os.path.exists(x) else f"{SORTIE}/{x}.png"
            deb = lire_image(chemin(c["debut"]), L, H)
            fin = lire_image(chemin(c["fin"]), L, H) if c.get("fin") else None
            o = w.WanFirstLastFrameToVideo.execute(textes[c["nom"]], non, vae, L, H, n, 1, deb, fin)
            pos, neg, lat = r(o, 0), r(o, 1), r(o, 2)
            del vae
            vider()
            for nom, de, a_, bruit, reste in [("High", 0, coupe, "enable", "enable"),
                                              ("Low", coupe, 10000, "disable", "disable")]:
                t1 = time.time()
                m = g.UnetLoaderGGUF().load_unet(f"Wan2.2-I2V-A14B-{nom}Noise-Q4_K_M.gguf")[0]
                m = nodes.LoraLoaderModelOnly().load_lora_model_only(
                    m, f"wan2.2_i2v_lightx2v_4steps_lora_v1_{nom.lower()}_noise.safetensors", 1.0)[0]
                m = a.ModelSamplingSD3().patch(m, 5.0)[0]
                lat = nodes.KSamplerAdvanced().sample(m, bruit, c.get("graine", 7), pas, 1.0, "euler", "simple",
                                                      pos, neg, lat, de, a_, reste)[0]
                del m
                vider()
                print(f"  {c['nom']} {nom} : {time.time()-t1:.0f} s", flush=True)
            vae = nodes.VAELoader().load_vae("wan_2.1_vae.safetensors")[0]
            im = nodes.VAEDecode().decode(vae, lat)[0]
            del vae, lat
            vider()
            rife = r(fi.FrameInterpolationModelLoader.execute("rife_v4.26.safetensors"))
            im = r(fi.FrameInterpolate.execute(rife, im, 2))
            del rife
            ecrire_clip(im.cpu(), 32, f"{SORTIE}/{c['nom']}.mp4")
            vider()
            print(f"CLIP {c['nom']} : {n/16:.1f} s de vidéo en {(time.time()-t0)/60:.1f} min", flush=True)


def ecrire_clip(im, ips, chemin):
    h, l = im.shape[1:3]
    tmp = chemin + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{l}x{h}",
                          "-r", str(ips), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "slow",
                          "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for k in range(im.shape[0]):
        p.stdin.write((im[k].numpy().clip(0, 1) * 255).round().astype("uint8").tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg a échoué")
    os.replace(tmp, chemin)


def finir(plan):
    """Agrandit chaque clip en 1080x1920 (Real-ESRGAN, licence BSD), puis les met bout à bout."""
    import numpy as np
    import torch
    from spandrel import ModelLoader
    poids = os.path.join(RACINE, "realesr-general-x4v3.pth")
    if not os.path.exists(poids):
        urllib.request.urlretrieve("https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/"
                                   "realesr-general-x4v3.pth", poids)
    ou = "cuda" if torch.cuda.is_available() else "cpu"
    modele = ModelLoader(device=ou).load_from_file(poids).model.eval()
    modele = modele.half() if ou == "cuda" else modele
    LF, HF = plan.get("final", [1080, 1920])
    faits = []
    for c in plan["clips"]:
        src, but = f"{SORTIE}/{c['nom']}.mp4", f"{SORTIE}/{c['nom']}_hd.mp4"
        if not os.path.exists(src):
            continue
        faits.append(but)
        if os.path.exists(but) and os.path.getmtime(but) > os.path.getmtime(src):
            continue
        t0 = time.time()
        l, h = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                                                 "stream=width,height", "-of", "csv=p=0", src]).decode().split(",")[:2])
        k = max(LF / l, HF / h)
        L2, H2 = round(l * k), round(h * k)
        lit = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                               stdout=subprocess.PIPE)
        ecrit = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                                  f"{LF}x{HF}", "-r", "32", "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset",
                                  "medium", "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart",
                                  but + ".tmp.mp4"], stdin=subprocess.PIPE)
        with torch.inference_mode():
            while True:
                b = lit.stdout.read(l * h * 3)
                if len(b) < l * h * 3:
                    break
                x = torch.from_numpy(np.frombuffer(b, "uint8").reshape(h, l, 3).copy()).to(ou)
                x = (x.half() if ou == "cuda" else x.float()).permute(2, 0, 1)[None] / 255
                y = modele(x).float()
                y = torch.nn.functional.interpolate(y, (H2, L2), mode="bicubic", antialias=True).clamp(0, 1)[0]
                y = y[:, (H2 - HF) // 2:(H2 - HF) // 2 + HF, (L2 - LF) // 2:(L2 - LF) // 2 + LF]
                ecrit.stdin.write((y * 255).round().byte().permute(1, 2, 0).cpu().numpy().tobytes())
        ecrit.stdin.close()
        if ecrit.wait() or lit.wait():
            raise SystemExit(f"{c['nom']} : agrandissement raté")
        os.replace(but + ".tmp.mp4", but)
        print(f"HD {c['nom']} : {time.time()-t0:.0f} s", flush=True)
    if len(faits) > 1:
        liste = os.path.join(RACINE, "liste.txt")
        with open(liste, "w") as f:
            f.writelines(f"file '{x}'\n" for x in faits)
        cmd("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", liste, "-c", "copy",
            f"{SORTIE}/bout_a_bout.mp4")
        print("Bout à bout :", f"{SORTIE}/bout_a_bout.mp4")


def planche(noms, chemin, par_clip=6, haut=420):
    """Une seule image pour juger : les images fixes, ou des instants réguliers d'un clip."""
    import io
    from PIL import Image
    vues = []
    for n in noms:
        f = f"{SORTIE}/{n}"
        if os.path.exists(f + ".mp4"):
            d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                               "csv=p=0", f + ".mp4"]))
            for k in range(par_clip):
                t = min(d * k / (par_clip - 1), d - 0.05)
                vues.append(Image.open(io.BytesIO(subprocess.check_output(
                    ["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", f + ".mp4", "-frames:v", "1", "-f",
                     "image2pipe", "-c:v", "png", "-"]))).convert("RGB"))
        elif os.path.exists(f + ".png"):
            vues.append(Image.open(f + ".png").convert("RGB"))
    vues = [v.resize((round(v.width * haut / v.height), haut)) for v in vues]
    tout = Image.new("RGB", (sum(v.width for v in vues), haut))
    x = 0
    for v in vues:
        tout.paste(v, (x, 0))
        x += v.width
    tout.save(chemin, quality=88)
    return chemin


if __name__ == "__main__":
    quoi = sys.argv[1]
    if quoi == "installer":
        installer()
    else:
        with open(sys.argv[2], encoding="utf-8") as fic:
            p = json.load(fic)
        {"images": images, "clips": clips, "finir": finir}[quoi](p)
