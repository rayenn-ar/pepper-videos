/* etude_video.js : regarder une vidéo entière dans le navigateur, sans la télécharger.
Outil de l'agent 2. À coller tel quel dans l'onglet où la vidéo est ouverte (YouTube, TikTok, Instagram), après la publicité s'il y en a une.
  await etude.lire(0.5)          une image toutes les 0,5 s ; environ 40 s pour une vidéo de 3 minutes ; rend l'état. Répéter etude.etat() jusqu'à fini: true
  etude.coupes(14)               les secondes où l'image change d'un coup. À vérifier sur la planche : un fondu ou un dessin au trait trompe la mesure
  etude.planche(0, 60, 1.5)      affiche 40 images datées par-dessus la page ; prendre une capture, puis etude.fermer()
Rien n'est enregistré : les images restent dans l'onglet et disparaissent avec lui. */
window.etude = (() => {
  const v = () => [...document.querySelectorAll('video')].sort((a, b) => b.clientWidth * b.clientHeight - a.clientWidth * a.clientHeight)[0];
  let T = [], fini = false, arret = 0;
  const attendre = (e, n, ms) => new Promise(r => { const f = () => { e.removeEventListener(n, f); r(); }; e.addEventListener(n, f); setTimeout(f, ms); });
  const etat = () => JSON.stringify({ images: T.length, fini, duree: v()?.duration, taille: [v()?.videoWidth, v()?.videoHeight] });
  async function boucle(pas) {
    const e = v(), k0 = ++arret; T = []; fini = false; e.muted = true; e.pause();
    const L = Math.round(192 * Math.min(1, e.videoWidth / e.videoHeight)), H = Math.round(L * e.videoHeight / e.videoWidth);
    for (let t = 0.1; t < e.duration - 0.2 && k0 === arret; t += pas) {
      const s = attendre(e, 'seeked', 4000); e.currentTime = t; await s; if (!e.paused) e.pause();
      const k = document.createElement('canvas'); k.width = L; k.height = H; k.getContext('2d').drawImage(e, 0, 0, L, H);
      let g = null; try { const c = document.createElement('canvas'); c.width = 32; c.height = 32; const x = c.getContext('2d'); x.drawImage(e, 0, 0, 32, 32); g = x.getImageData(0, 0, 32, 32).data; } catch (_) { /* vidéo d'un autre domaine : pas de mesure, seulement les planches */ }
      T.push({ t: +t.toFixed(1), g, k });
    }
    fini = true;
  }
  return {
    etat,
    async lire(pas = 0.5) { boucle(pas); await new Promise(r => setTimeout(r, 5000)); return etat(); },
    coupes(seuil = 14) {
      if (!T[0]?.g) return 'mesure impossible ici : compter les plans sur les planches';
      return T.map((f, i) => { if (!i) return [0, 0]; let d = 0; for (let j = 0; j < f.g.length; j += 4) for (let c = 0; c < 3; c++) d += Math.abs(f.g[j + c] - T[i - 1].g[j + c]); return [f.t, Math.round(d / 3072)]; }).filter(a => a[1] >= seuil).map(a => a.join(':')).join(' ');
    },
    planche(de, a, pas) {
      document.getElementById('etude-planche')?.remove();
      const W = innerWidth, H = innerHeight, haut = T[0].k.height > T[0].k.width, co = haut ? 14 : 8, ro = haut ? 3 : 5, w = Math.floor(W / co), h = Math.floor(H / ro);
      const s = document.createElement('canvas'); s.id = 'etude-planche'; s.width = W; s.height = H; s.style.cssText = 'position:fixed;left:0;top:0;z-index:2147483647';
      const g = s.getContext('2d'); g.fillStyle = '#222'; g.fillRect(0, 0, W, H); g.font = '12px sans-serif'; let n = 0, t = de;
      for (; t <= a && n < co * ro; t += pas, n++) {
        const f = T.reduce((p, q) => Math.abs(q.t - t) < Math.abs(p.t - t) ? q : p), X = (n % co) * w, Y = Math.floor(n / co) * h, z = Math.min((w - 2) / f.k.width, (h - 16) / f.k.height);
        g.drawImage(f.k, X + 1, Y + 1, f.k.width * z, f.k.height * z); g.fillStyle = '#ff0'; g.fillText(f.t.toFixed(1) + ' s', X + 4, Y + h - 4);
      }
      (document.querySelector('dialog[open]') || document.body).appendChild(s); return `${n} images, jusqu'à ${(t - pas).toFixed(1)} s`;
    },
    fermer() { document.getElementById('etude-planche')?.remove(); }
  };
})(); 'prêt'
