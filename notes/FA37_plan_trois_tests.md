# FA37 annexe : plan « Trois prochains tests pour abc » (ChatGPT), avec relectures

Auteur du plan : ChatGPT (IA), 13 déc. 2026, transmis par Julien. Relu par Claude (13 déc., ~01:15, Paris) puis à l'aveugle par Grok (« tient avec retouches »). Aucune nouveauté revendiquée.

## Statuts après relecture
Légende : **vérifié** = relu par les deux relecteurs (et contrôlé numériquement quand c'est indiqué) ; **annoncé** = affirmé sans preuve dans le plan.

### Partie 1 (certificats de hits)
- B < ∞ ⇔ q > 13/10 : **vérifié** (exhaustif c ≤ 4 000 par Grok ; 5 529 triplets du catalogue, FA37). Retouche : définir q (qualité) et ne pas réutiliser la lettre q pour un premier.
- Un premier ne suffit jamais ; deux premiers : un sur b, un sur c : **vérifié** (Grok : 0 certificat à un premier pour c ≤ 4 000 ; FA37 : 10 certificats à deux premiers, tous sur (b, c)).
- Équivalence 0 < vq^ℓ − up^k < c^(10/13)/(pquv) : **vérifié**.
- k, ℓ ≥ 5 sous pq ≤ c^(1/13) : **vérifié** ; retouche : la parenthèse ne justifie que k, écrire aussi q^(ℓ−1) > p·c^(3/13) ≥ 16q³.
- Cas u = v = 1, pgcd ≥ 5 : **vérifié**. (Claude : c'est un cas de la conjecture de Pillai.)
- Proposition « au plus K_θ^s triplets par ensemble de s premiers et par tranche » : **vérifié** ligne à ligne. K_(3/13) = 433 ; vaut dès X ≥ 165 141. Point clé à écrire : les trois mineurs ab′ − a′b, ac′ − a′c, bc′ − b′c sont égaux au signe près (c = a + b). Gain réel : borne uniforme en S et effective (Bugeaud–Evertse–Győry ne donne que la finitude à S fixé, non effective).
- Conséquence X^(η+o(1)) : **vérifié**, mais faible pour η grand. Bernert–Browning–Lichtman–Teräväinen (arXiv 2410.12234, prop. 1.1, vérifiée par Claude et Grok) donne déjà N_λ(X) ≪ X^(2λ/3+ε), soit X^(20/39) à λ = 10/13. La conséquence ne bat cette borne triviale que pour η < 20/39 ; à η = 10/13 elle est moins bonne.
- Deux premiers mobiles, X^(1/26+ρ)(log X)³ : **vérifié après réparation**. Phrase fausse telle qu'écrite : « deux choix r < r′ du second premier donnent un écart ≥ w r^(j−1) » échoue si les exposants diffèrent (2⁸ − 3⁵ = 13 < 2⁷). Réparation gratuite (Grok) : raisonner à exposant j fixé (au plus un r par j), puis sommer sur j ≤ log₂(2X), qui fournit le troisième log.
- Lien avec le n° 13 d'Alpöge : **annoncé** (dépend d'une synthèse IA des énoncés).

### Partie 2 (rang 17, cubes et carrés)
- Exposants 275/26, 67/13, 67/26, 39/67 ; cubes 15/4, 3/2, −3/5 : **vérifié** (fractions exactes). D_3 ≤ √P·|a| : vérifié exhaustivement pour P²a ≤ 4 000 (Grok).
- Préparation (rad(PQD) = X^(5/2+o(1)), |A| = X^(16+o(1)), perte o(log X) jusqu'à Z, hors de o(X^(3/2)) lignes) : **annoncé**. Retouche : la démontrer, définir « perte », écrire c = 4Q^17.
- König–Legrand th. 3.12 : énoncé **vérifié** (minoration du radical sous abc). Les exposants de comptage 1/2 et 1/3 n'y sont pas : ils se déduisent (H⁶ ≪ √(Y·H⁸) ; H⁷ ≪ Y^(2/3)H³), déduction vérifiée. Retouche : l'écrire, avec le facteur 2 de ±P.
- Progrès sur FA36 : min |h_i| ≤ X^(67/26) au lieu de X⁵, car la condition de hit est utilisée en entier.

### Partie 3 (récurrences linéaires)
- Formule de dimension et équivalence « récurrence linéaire ⇔ nombre fini de premiers de Lucas–Wieferich » : **vérifié**. Quasi formel : bon no-go court, sans contenu sur l'infinitude. Retouche : définir τ′_p, r_p et « premier de Lucas–Wieferich » (r_p ≥ 2).

### Citations
- [B] Bugeaud–Evertse–Győry, arXiv 1708.08290, prop. 3.1, p. 13 : **vérifié**. [K] König–Legrand, arXiv 1904.05051, th. 3.12, p. 15 : **vérifié**. BBLT arXiv 2410.12234 : prop. 1.1, th. 1.2 ((23λ+3)/40), th. 1.3 (0,6) : **vérifié**.

## Texte du plan (tel que reçu)

Plan interne du 13 décembre 2026, rédigé par ChatGPT (IA) pour relecture. Aucune priorité revendiquée. Les numéros entre parenthèses renvoient à la liste des 41 énoncés [A], pas aux numéros de fiches FA. Aucun énoncé annoncé dans cette liste n'est tenu pour acquis.

Priorité proposée. Commencer par les deux premiers variables pour travailler sur abc directement. Garder la séparation des carrés et des cubes comme projet indépendant sur Lucas. Utiliser le dernier test pour délimiter ce qu'une récurrence peut représenter.

## 1. Combien de premiers suffisent à certifier un hit ? (12–13)
Soient $a+b=c$ des entiers positifs premiers entre eux, $a\le b$, $N=abc$, et $\theta=3/13$. Pour un ensemble fini $S$ de premiers divisant $N$, posons $M_S=\prod_{p\in S}p$, $[N]_S=\prod_{p\in S}p^{v_p(N)}$, $E_S=[N]_S/M_S$. On peut écarter de $S$ les premiers d'exposant un. Appelons $S$ un certificat si $E_S>ab\,c^\theta$. Notons $B(a,b,c)$ le minimum de $M_S$ sur les certificats, ou $+\infty$ s'il n'y en a pas.

Démontré. Le maximum de $E_S$ est $N/\operatorname{rad}(N)$. Par conséquent $B(a,b,c)<\infty\iff\operatorname{rad}(N)<c^{10/13}\iff q>13/10$. Le filtre $B\le c^\eta$ donne des sous-familles emboîtées. À $\eta=10/13$ il contient tous les hits au seuil choisi. À $\eta=1/13$, pris ici comme premier test et non comme constante optimale, il exige que les répétitions décisives se concentrent sur des premiers dont le produit est petit.

Le premier cas mobile. Un premier seul ne suffit jamais puisque $E_{\{p\}}\le c/2\le ab$. Si deux premiers suffisent, ils doivent porter sur $b$ et $c$, chacun sur un terme différent. En effet, sur un même terme leur contribution serait encore $\le c/2$. Et si l'un des deux grands termes restait intact, on aurait $N/E_S\ge 2\cdot c/2\ge c$, contre $N/E_S<c^{10/13}$.

Écrivons donc $b=up^k$, $c=vq^\ell$, avec $p,q$ premiers distincts, $p\nmid u$, $q\nmid v$, $k,\ell\ge2$ et $(b,c)=1$. Pour $S=\{p,q\}$ et $b<c$ : $E_S>ab\,c^{3/13}\iff 0<vq^\ell-up^k<c^{10/13}/(pquv)$, $c=vq^\ell$. Le triplet $3+5^3=2^7$ illustre l'équivalence, sans remplir la contrainte $pq\le c^{1/13}$. Sous cette contrainte, $k,\ell\ge5$ ($p^{k-1}=b/(pu)>(q/2)c^{3/13}$, alors que $p^3\le c^{3/13}/q^3$).

Objectif proposé. Avec $pq\le c^{1/13}$, démontrer la finitude, ou commencer par une économie de puissance. Pour $u=v=1$ et $d=\gcd(k,\ell)\ge5$ : différence de deux puissances $d$-ièmes $\ge c^{1-1/d}\ge c^{4/5}$, cas exclu. L'argument ne s'étend pas tel quel aux multiplicateurs libres.

Proposition (sans abc). Pour $X$ assez grand et tout ensemble fixé pour la tranche, de $s\ge1$ premiers, le nombre de triplets certifiés par cet ensemble avec $X\le c<2X$ est au plus $K_\theta^s$, $K_\theta=\lceil 3e(1+12/\theta)\rceil$. Preuve : enregistrer pour chaque premier le terme qu'il divise et $j_p=\lfloor 2s\,v_p(N)\log p/(\theta\log X)\rfloor$ ; $\sum j_p\le 12s/\theta$ ; au plus $3^s\binom{s+\lfloor12s/\theta\rfloor}{s}\le K_\theta^s$ enregistrements. Deux triplets de même enregistrement : $\Delta=ab'-a'b$ divisible par $m=\prod p^{\min(v_p(N),v_p(N'))}$ (pour les premiers affectés à $c$, $\Delta=ac'-a'c$). $m\ge X^{-\theta/2}\max([N]_S,[N']_S)>X^{\theta/2}\max(ab,a'b')$ ; $|\Delta|\le4\max(ab,a'b')$ ; donc $\Delta=0$ pour $X^{\theta/2}>4$.

Conséquence. $\#\{X\le c<2X:B(a,b,c)\le c^\eta\}\ll_{\eta,\theta}X^\eta(1+\log X)^{K_\theta-1}=X^{\eta+o(1)}$ (via $K^{\omega(m)}\le\tau_K(m)$).

Cité puis déduit. Pour un même $S$, Bugeaud–Evertse–Győry [B, prop. 3.1] appliqué à $xy(x+y)$ donne $N/[N]_S\gg_{S,\varepsilon}c^{1-\varepsilon}$ ; un certificat exige $N/[N]_S<c^{1-\theta}/M_S$ : finitude à $S$ fixé.

Pourquoi le n° 13 est pertinent : implication conditionnelle via (28)–(31) de [A] (formes $x,y,x+y$, places de $S$) ; coût de hauteur $B_0(1+\log M_S)$ ; ne donne pas $\eta=1/13$.

Premier gain sur les deux premiers variables (démontré). Sous $pq\le c^{1/13}$ et $uv\le X^\rho$ : $\#\ll_\rho X^{1/26+\rho}(1+\log X)^3$. Le plus petit premier $\le(2X)^{1/26}$ ; un grand terme fixé, l'autre à distance $\le(2X)^{10/13}$ ; deux choix $r<r'$ du second premier donnent un écart $\ge wr^{j-1}\ge (X/2)/(2X)^{1/13}\gg X^{12/13}$. Économie de puissance dès $\rho<1/26$. Critère : $\rho=1/52$, traiter le complément $uv>X^{1/52}$, viser $O(X^{1/13-\delta})$.

## 2. Rang 17, séparer les cubes des carrés
Boîte primitive $1<Q\le X$, $0<P^2<4Q$, $(P,Q)=1$, $t=Q/P^2$, $D=4Q-P^2$, $F_i(A,B)=N(A-\theta_iB)$, $\theta_i=2+\zeta_{s_i}+\zeta_{s_i}^{-1}$, $(s_1,s_2)=(17,34)$, $A=A_1A_2$. Radical de Lucas = celui de $2PQDA$.
$N_{2,i}(Y)$ : nombre de $t$ dont le noyau sans carré de $F_i(v,u)$ est $\le Y$. $N_{3,i}(Y)$ : nombre de $t$ avec $vF_i(v,u)=dm^3$, $d$ sans cube, $D_3(d)\le Y$ ($|d|=d_1d_2^2$, $D_3=d_1\sqrt{d_2}$).
Bornes suffisantes : $N_{2,i}(Y)\ll Y^{\kappa_2+o(1)}$, $\kappa_2<39/67$ ; $N_{3,i}(Y)\ll Y^{2/5}$.
Préparation : hors de $o(X^{3/2})$ lignes, $|A|=X^{16+o(1)}$, $\operatorname{rad}(PQD)=X^{5/2+o(1)}$, perte $o(\log X)$ jusqu'à $Z=X^{3/2}\sqrt{\log X}$.
Cubes : $p>Z$, $p^3\mid A_i$, $D_3(P^2A_i)\le\sqrt P|a|\ll X^{15/4}(\log X)^{-3/2}$, donc $O(X^{3/2}(\log X)^{-3/5})$ lignes.
Cas restant : $\operatorname{rad}(A)\le X^{275/26+o(1)}$, $|h_1h_2|\le X^{67/13+o(1)}$, $\min|h_i|\le X^{67/26+o(1)}$, seuil $(67/26)\kappa_2<3/2$.
Sous abc (König–Legrand [K, th. 3.12]) : exposants $1/2$ et $1/3$, avec marge. Premier test pratique : $o(X^{3/2})$ lignes avec $p^3\mid A_i$, $p>Z$.

## 3. Récurrences linéaires et perte de Wieferich (40–41)
$M_d=\prod_{\tau'_p=d,\ r_p\ge2}p^{r_p-1}$, $L(n)=\sum_{d\mid n}\log M_d$ ; $\dim_{\mathbb Q}\operatorname{Vect}\{L(1),\dots,L(N)\}=\#\{d\le N:M_d>1\}$. Une récurrence linéaire fixe d'ordre $k$ sur un corps de nombres $K$ a une dimension $\le k[K:\mathbb Q]$. Une telle récurrence existe exactement si la ligne a un nombre fini de premiers de Lucas–Wieferich. Ne décide ni l'infinité ni la convergence de $W$.

## Sources (telles que données)
[A] Synthèse des 41 énoncés d'Alpöge (Rubinstein, version 0.5, IA). [B] Bugeaud–Evertse–Győry, arXiv 1708.08290, prop. 3.1. [K] König–Legrand, arXiv 1904.05051, th. 3.12. [H] Lucas17_Hasse (ChatGPT). [L] Atlas_FA26_FA16 (ChatGPT).
