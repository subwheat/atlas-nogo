# Front 2 — Feuille A de relecture indépendante

18 décembre 2026 • Premier passage

Lis seulement cette feuille et, si nécessaire, le préprint [S] indiqué à la fin. Ne cherche ni le manuscrit ATLAS ni les retours des autres lecteurs. Indique les éléments de ce problème que tu connaissais avant cette lecture. Toute référence non contrôlée doit être signalée. Si une étape résiste, isole-la. Ne donne pas pour établies les conclusions que tu ne peux pas démontrer.

## Population et suite

Un départ est un couple $0<a<b$ premier entre eux, $c=a+b\le H$ impair, $5\nmid abc$, $d=b-a$ et $c^2-2d^2=7u^2$ pour un entier $u>0$. Moyenne uniforme. On pose $U_0=0$, $U_1=1$, $U_{j+2}=2d U_{j+1}-c^2 U_j$. On retient les nombres premiers $p\nmid 2c(d^2-c^2)$. Leur rang $\tau_p$ est le premier indice positif de divisibilité par $p$. On note $n'=n/\gcd(n,2)$ et
$$
W_Y^{[n]}=\frac1{n'}\sum_{\tau_p=n,\, p\le Y}(v_p(U_n)-1)\log p.
$$

On peut admettre les faits élémentaires suivants. Les départs sont en bijection avec les pentes réduites $m/q$ où $q>0$,
$$
C=3q^2+4mq+6m^2,\quad B=q^2+6mq+2m^2,\quad V=q^2-2m^2,\quad
h=\gcd(C,B)\mid14,
$$
$B,V>0$, $5\nmid C$, $C\le hH$. On a $(c,d,u)=(C,B,V)/h$ et $|m|<q\le\sqrt{6H}$. La population vaut $\sqrt{14}H/(12\pi)+O(\sqrt H\log H)$.

## Travail demandé

1. Compter les couples (départ, premier) avec $p>H^{24/25}$ et $p^2\mid 98u^4-c^4$. Peut-on obtenir $o(H/\log H)$ sans borne supérieure sur $p$ ? Contrôler aussi les valuations supérieures.
2. Pour $n\ge7$ fixé, déterminer si la moyenne de $W_Y^{[n]}$ possède une limite uniforme pour $H\le Y\le+\infty$. Si possible, déterminer celle du rang 8 et expliciter l'erreur.
3. Isoler la dépendance en $n$ dans chaque estimation. Existe-t-il une fenêtre de rangs $7\le n\le M(H)$, avec $M(H)\to\infty$, sur laquelle la somme des moyennes converge vers la série des constantes ?
4. Question indépendante. Que peut-on établir pour le poids où $v_p(U_n)-1$ est remplacé par $(v_p(U_n)-k+1)_+$, $k\ge2$ ?

Tu peux employer comme boîte noire [S], OpenAI, *Absolute spectral height inequalities on the projective line*, version du 14 décembre 2026, 207 pages, fournie séparément. Distingue tout résultat fondé sur [S] d'un argument élémentaire. Le but est de travailler sans hypothèse abc et sans invoquer l'inégalité tronquée de Vojta.

Arrête-toi après ce premier retour. Date et conserve le texte d'origine, avec son empreinte SHA-256 si tu peux la calculer. La seconde étape sera communiquée séparément.
