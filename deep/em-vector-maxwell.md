# Από τη διανυσματική ανάλυση στον Maxwell: έξι λυμένα παραδείγματα

Ένθετο για τον διδάσκοντα. Στο ένθετο [Διανυσματική ανάλυση και δυναμικά](deep.html?id=em-vectors) είδαμε τα εργαλεία, και στις [εξισώσεις Maxwell](deep.html?id=maxwell) τους νόμους. Εδώ τα δένουμε. Κάθε παράδειγμα παίρνει **ένα** εργαλείο της διανυσματικής ανάλυσης και δείχνει πώς γίνεται **ένας** νόμος, σε ολοκληρωτική και σε διαφορική μορφή, με όλα τα ενδιάμεσα βήματα. Είναι κλασικά προβλήματα των βιβλίων (Griffiths κεφ. 2, 5, 7, 9), λυμένα από την αρχή με δικούς μας αριθμούς, και τα αποτελέσματα έχουν ελεγχθεί και συμβολικά.

| # | Εργαλείο | Νόμος | Πρόβλημα |
| --- | --- | --- | --- |
| 1 | θεώρημα απόκλισης | Gauss | φορτισμένη σφαίρα |
| 2 | θεώρημα Stokes | Ampère | χοντρό σύρμα |
| 3 | στροβιλισμός, επικαμπύλιο | $\nabla\times\mathbf{E} = 0$ | είναι αυτό ηλεκτροστατικό πεδίο; |
| 4 | Stokes με χρόνο | Faraday | σωληνοειδές 400 Hz |
| 5 | $\nabla\cdot(\nabla\times) = 0$ | Ampère–Maxwell | πυκνωτής που φορτίζεται |
| 6 | $\nabla\times\nabla\times$ | και οι τέσσερις | επίπεδο κύμα |

Στο τέλος υπάρχει ένας πίνακας με την απόκλιση, τον στροβιλισμό και τη λαπλασιανή σε κυλινδρικές και σφαιρικές συντεταγμένες.

---

## 1. Θεώρημα απόκλισης → νόμος του Gauss: φορτισμένη σφαίρα

**Η σύνδεση.** Ο νόμος του Gauss σε ολοκληρωτική μορφή λέει ότι η ροή από μια κλειστή επιφάνεια είναι το φορτίο μέσα διά $\epsilon_0$. Το θεώρημα απόκλισης μετατρέπει τη ροή σε ολοκλήρωμα όγκου:

$$\oint_S\mathbf{E}\cdot d\mathbf{a} = \int_V(\nabla\cdot\mathbf{E})\,dV$$

$$\frac{Q_{\text{μέσα}}}{\epsilon_0} = \int_V\frac{\rho}{\epsilon_0}\,dV$$

Τα δύο δεξιά μέλη είναι ίσα για **κάθε** όγκο $V$, άρα οι ολοκληρωτέες ποσότητες είναι ίσες σε κάθε σημείο:

$$\nabla\cdot\mathbf{E} = \frac{\rho}{\epsilon_0}$$

**Πρόβλημα.** Σφαίρα ακτίνας $R = 10$ cm έχει φορτίο $Q = 10$ nC ομοιόμορφα κατανεμημένο στον όγκο της. (α) Βρες το $\mathbf{E}$ μέσα και έξω. (β) Επαλήθευσε τη διαφορική μορφή. (γ) Βρες το δυναμικό και έλεγξε την εξίσωση Poisson.

**Λύση.** (α) Από συμμετρία, $\mathbf{E} = E(r)\hat{\mathbf{r}}$. Παίρνουμε σφαίρα Gauss ακτίνας $r$. Η ροή είναι $E(r)\cdot4\pi r^2$.

- Για $r < R$ κλείνει φορτίο $Q\,r^3/R^3$:

$$E\,4\pi r^2 = \frac{Q r^3}{\epsilon_0 R^3} \quad\Rightarrow\quad E = \frac{Q\,r}{4\pi\epsilon_0 R^3}$$

- Για $r > R$ κλείνει όλο το $Q$:

$$E = \frac{Q}{4\pi\epsilon_0 r^2}$$

Αριθμητικά, η πυκνότητα είναι $\rho = Q/(\tfrac43\pi R^3) = 2{,}39\ \mu$C/m³, και στην επιφάνεια $E(R) = 8{,}99$ kV/m.

(β) Σε σφαιρικές συντεταγμένες, για ακτινικό πεδίο:

$$\nabla\cdot\mathbf{E} = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2E_r\right)$$

- Μέσα:

$$\frac{1}{r^2}\frac{d}{dr}\left(\frac{Q r^3}{4\pi\epsilon_0 R^3}\right) = \frac{3Q}{4\pi\epsilon_0 R^3} = \frac{\rho}{\epsilon_0} \quad \checkmark$$

- Έξω: $r^2E_r = Q/4\pi\epsilon_0$ είναι σταθερό, άρα $\nabla\cdot\mathbf{E} = 0$ ✓. Εκεί δεν υπάρχει φορτίο.

Η διαφορική μορφή είναι **τοπική**: σε κάθε σημείο «βλέπει» μόνο το φορτίο εκεί. Η ολοκληρωτική είναι **καθολική**: μετρά όλο το φορτίο μέσα στην επιφάνεια.

(γ) Ολοκληρώνουμε $V(r) = -\int_\infty^r E\,dr$:

- Έξω: $V = Q/(4\pi\epsilon_0 r)$.
- Μέσα: προσθέτουμε το κομμάτι από το $R$ στο $r$:

$$V(r) = \frac{Q}{4\pi\epsilon_0 R}\left(\frac{3}{2} - \frac{r^2}{2R^2}\right)$$

Στο κέντρο $V(0) = 1{,}35$ kV, στην επιφάνεια $V(R) = 0{,}90$ kV. Έλεγχος με τη λαπλασιανή:

$$\nabla^2V = \frac{1}{r^2}\frac{d}{dr}\left(r^2\frac{dV}{dr}\right) = \frac{1}{r^2}\frac{d}{dr}\left(-\frac{Q r^3}{4\pi\epsilon_0 R^3}\right) = -\frac{3Q}{4\pi\epsilon_0R^3} = -\frac{\rho}{\epsilon_0} \quad \checkmark$$

Τρία επίπεδα (ροή, απόκλιση, λαπλασιανή) λένε το ίδιο πράγμα.

<figure><img src="assets/img/em/maxwell-profiles.svg" alt="Προφίλ πεδίων σφαίρας, σύρματος και σωληνοειδούς"><figcaption>Το ίδιο μοτίβο τρεις φορές: ανάλογο της απόστασης μέσα, φθίνει έξω. Είναι η υπογραφή του Gauss και του Stokes σε συμμετρικά προβλήματα.</figcaption></figure>

---

## 2. Θεώρημα Stokes → νόμος του Ampère: χοντρό σύρμα

**Η σύνδεση.** Ο νόμος του Ampère σε ολοκληρωτική μορφή:

$$\oint_C\mathbf{B}\cdot d\mathbf{l} = \mu_0 I_{\text{μέσα}} = \mu_0\int_S\mathbf{J}\cdot d\mathbf{a}$$

Ο Stokes μετατρέπει το αριστερό μέλος σε $\int_S(\nabla\times\mathbf{B})\cdot d\mathbf{a}$. Η ισότητα ισχύει για κάθε επιφάνεια, άρα:

$$\nabla\times\mathbf{B} = \mu_0\mathbf{J}$$

**Πρόβλημα.** Χάλκινος αγωγός ακτίνας $a = 2$ mm διαρρέεται από 50 A, ομοιόμορφα κατανεμημένα (σε DC). (α) Βρες το $\mathbf{B}$ μέσα και έξω. (β) Επαλήθευσε τη διαφορική μορφή σε κυλινδρικές συντεταγμένες. (γ) Τι αλλάζει αν το ρεύμα δεν είναι ομοιόμορφο αλλά $J = \kappa s$;

**Λύση.** (α) Από συμμετρία $\mathbf{B} = B(s)\hat{\boldsymbol{\phi}}$. Παίρνουμε κύκλο Ampère ακτίνας $s$, όπου $\oint\mathbf{B}\cdot d\mathbf{l} = 2\pi s B$.

- Μέσα κλείνει ρεύμα $I s^2/a^2$:

$$B = \frac{\mu_0 I s}{2\pi a^2}$$

- Έξω κλείνει όλο το $I$:

$$B = \frac{\mu_0 I}{2\pi s}$$

Η πυκνότητα ρεύματος είναι $J = I/\pi a^2 \approx 4\times10^6$ A/m², και στην επιφάνεια $B(a) = 5$ mT, εκατό φορές το γήινο πεδίο.

(β) Για $\mathbf{B} = B_\phi(s)\hat{\boldsymbol{\phi}}$, η μόνη συνιστώσα του στροβιλισμού είναι:

$$(\nabla\times\mathbf{B})_z = \frac{1}{s}\frac{\partial}{\partial s}(sB_\phi)$$

- Μέσα:

$$\frac{1}{s}\frac{d}{ds}\left(\frac{\mu_0 I s^2}{2\pi a^2}\right) = \frac{\mu_0 I}{\pi a^2} = \mu_0 J \quad \checkmark$$

- Έξω: $sB_\phi = \mu_0 I/2\pi$ είναι σταθερό, άρα ο στροβιλισμός είναι μηδέν ✓. Εδώ ξανασυναντάμε το «πεδίο που γυρίζει χωρίς στροβιλισμό» του προηγούμενου ενθέτου.

(γ) Με $J = \kappa s$, το ρεύμα μέσα σε ακτίνα $s$ είναι:

$$I(s) = \int_0^s\kappa s'\cdot2\pi s'\,ds' = \frac{2\pi\kappa s^3}{3} \quad\Rightarrow\quad B = \frac{\mu_0 I(s)}{2\pi s} = \frac{\mu_0\kappa s^2}{3}$$

Έλεγχος: $\frac{1}{s}\frac{d}{ds}\left(\frac{\mu_0\kappa s^3}{3}\right) = \mu_0\kappa s = \mu_0 J$ ✓. Μια τέτοια κατανομή, με περισσότερο ρεύμα προς τα έξω, είναι μια πρώτη προσέγγιση του [επιδερμικού φαινομένου](deep.html?id=em-skin) σε AC.

---

## 3. Στροβιλισμός και επικαμπύλια: είναι αυτό ηλεκτροστατικό πεδίο;

**Η σύνδεση.** Στην ηλεκτροστατική $\nabla\times\mathbf{E} = 0$ (Faraday με $\partial\mathbf{B}/\partial t = 0$). Ένα πεδίο με μη μηδενικό στροβιλισμό **δεν μπορεί** να παραχθεί από στατικά φορτία, όσο έξυπνα κι αν τα τοποθετήσουμε.

**Πρόβλημα.** Δίνονται δύο πεδία ($k$ σταθερά με κατάλληλες μονάδες):

$$\mathbf{E}_1 = k\left(y^2,\ 2xy + z^2,\ 2yz\right)$$

$$\mathbf{E}_2 = k\left(xy,\ 2yz,\ 3xz\right)$$

(α) Ποιο μπορεί να είναι ηλεκτροστατικό; (β) Για αυτό, βρες το δυναμικό και την πυκνότητα φορτίου που το παράγει. (γ) Για το άλλο, υπολόγισε το $\oint\mathbf{E}\cdot d\mathbf{l}$ γύρω από ένα τετράγωνο και επαλήθευσε τον Stokes.

**Λύση.** (α) Σε καρτεσιανές:

$$\nabla\times\mathbf{E} = \left(\frac{\partial E_z}{\partial y} - \frac{\partial E_y}{\partial z},\ \frac{\partial E_x}{\partial z} - \frac{\partial E_z}{\partial x},\ \frac{\partial E_y}{\partial x} - \frac{\partial E_x}{\partial y}\right)$$

- Για το $\mathbf{E}_1$: $(2z - 2z,\ 0 - 0,\ 2y - 2y) = \mathbf{0}$. **Μπορεί να είναι ηλεκτροστατικό.**
- Για το $\mathbf{E}_2$: $k(0 - 2y,\ 0 - 3z,\ 0 - x) = -k(2y, 3z, x) \neq 0$. **Αδύνατο.**

(β) Ολοκληρώνουμε $V = -\int\mathbf{E}_1\cdot d\mathbf{l}$ από την αρχή στο $(x, y, z)$. Το αποτέλεσμα δεν εξαρτάται από τη διαδρομή, οπότε διαλέγουμε την πιο βολική: πρώτα κατά $x$, μετά κατά $y$, μετά κατά $z$.

- Από $(0,0,0)$ σε $(x,0,0)$: $E_x = k\cdot0^2 = 0$, συνεισφορά 0.
- Από $(x,0,0)$ σε $(x,y,0)$: $E_y = k(2xy' + 0)$, άρα $\int_0^y 2kxy'\,dy' = kxy^2$.
- Από $(x,y,0)$ σε $(x,y,z)$: $E_z = 2kyz'$, άρα $\int_0^z 2kyz'\,dz' = kyz^2$.

$$V(x,y,z) = -k\left(xy^2 + yz^2\right)$$

Έλεγχος: $-\nabla V = k\left(y^2,\ 2xy + z^2,\ 2yz\right) = \mathbf{E}_1$ ✓. Από τον Gauss:

$$\rho = \epsilon_0\nabla\cdot\mathbf{E}_1 = \epsilon_0k(0 + 2x + 2y) = 2\epsilon_0 k(x + y)$$

Ένα συγκεκριμένο, ανομοιόμορφο νέφος φορτίου παράγει αυτό το πεδίο.

(γ) Τετράγωνο πλευράς 1 στο επίπεδο $z = 0$, με φορά $(0,0)\to(1,0)\to(1,1)\to(0,1)\to(0,0)$. Στο $z = 0$ είναι $\mathbf{E}_2 = k(xy, 0, 0)$.

| Πλευρά | Ολοκλήρωμα |
| --- | --- |
| $y = 0$, $x$: 0 → 1 | $E_x = 0$ → **0** |
| $x = 1$, $y$: 0 → 1 | $E_y = 0$ → **0** |
| $y = 1$, $x$: 1 → 0 | $\int_1^0 kx\,dx = -k/2$ |
| $x = 0$, $y$: 1 → 0 | $E_y = 0$ → **0** |

$$\oint\mathbf{E}_2\cdot d\mathbf{l} = -\frac{k}{2}$$

Stokes: $\int(\nabla\times\mathbf{E}_2)\cdot\hat{\mathbf{z}}\,da = \int_0^1\!\!\int_0^1(-kx)\,dx\,dy = -k/2$ ✓.

Ένα φορτίο που κάνει τον γύρο του τετραγώνου θα κέρδιζε ή θα έχανε ενέργεια, χωρίς πηγή: ένα αεικίνητο. Γι' αυτό το $\mathbf{E}_2$ δεν μπορεί να είναι στατικό. **Μπορεί** όμως να είναι επαγόμενο πεδίο, αν υπάρχει μεταβαλλόμενο $\mathbf{B}$ με $\partial\mathbf{B}/\partial t = k(2y, 3z, x)$. Τότε η ενέργεια έρχεται από αυτό, όπως στο επόμενο παράδειγμα.

---

## 4. Stokes με χρόνο → νόμος του Faraday: σωληνοειδές 400 Hz

**Η σύνδεση.** Ο Faraday σε ολοκληρωτική μορφή:

$$\oint_C\mathbf{E}\cdot d\mathbf{l} = -\frac{d}{dt}\int_S\mathbf{B}\cdot d\mathbf{a}$$

Αν η καμπύλη είναι ακίνητη, η παράγωγος μπαίνει μέσα στο ολοκλήρωμα. Ο Stokes στο αριστερό μέλος δίνει:

$$\int_S(\nabla\times\mathbf{E})\cdot d\mathbf{a} = -\int_S\frac{\partial\mathbf{B}}{\partial t}\cdot d\mathbf{a} \quad\Rightarrow\quad \nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t}$$

**Πρόβλημα.** Μακρύ σωληνοειδές ακτίνας $R = 2$ cm με πεδίο $B(t) = B_0\sin\omega t$, $B_0 = 1{,}5$ T, $f = 400$ Hz, μηδέν έξω. (α) Βρες το επαγόμενο $\mathbf{E}$ μέσα και έξω. (β) Επαλήθευσε τη διαφορική μορφή. (γ) Ποια είναι η φορά του;

**Λύση.** (α) Από συμμετρία $\mathbf{E} = E_\phi(s)\hat{\boldsymbol{\phi}}$: οι γραμμές του είναι κύκλοι, όπως του $\mathbf{B}$ γύρω από ένα σύρμα. Σε κύκλο ακτίνας $s$:

- Μέσα:

$$2\pi s E_\phi = -\pi s^2\dot B \quad\Rightarrow\quad E_\phi = -\frac{s}{2}\dot B$$

- Έξω:

$$2\pi s E_\phi = -\pi R^2\dot B \quad\Rightarrow\quad E_\phi = -\frac{R^2}{2s}\dot B$$

Με $\dot B = B_0\omega\cos\omega t$, το πλάτος στο $s = R$ είναι $\tfrac{R}{2}B_0\omega = 0{,}01\times1{,}5\times2513 \approx 38$ V/m.

(β) $(\nabla\times\mathbf{E})_z = \frac{1}{s}\frac{\partial}{\partial s}(sE_\phi)$.

- Μέσα:

$$\frac{1}{s}\frac{d}{ds}\left(-\frac{s^2}{2}\dot B\right) = -\dot B \quad \checkmark$$

- Έξω: $sE_\phi$ είναι σταθερό, άρα στροβιλισμός μηδέν. Σωστό, αφού εκεί $\dot B = 0$ ✓.

Η μαθηματική δομή είναι **ακριβώς** ίδια με το παράδειγμα 2, με $-\partial\mathbf{B}/\partial t$ στη θέση του $\mu_0\mathbf{J}$. Ό,τι ξέρεις για το $\mathbf{B}$ γύρω από ρεύματα το ξέρεις και για το $\mathbf{E}$ γύρω από μεταβαλλόμενη ροή. Το γράφημα πάνω το δείχνει: τα δύο τελευταία προφίλ έχουν το ίδιο σχήμα.

(γ) Το μείον είναι ο κανόνας του Lenz: όταν το $B$ αυξάνεται κατά $+z$, το $\mathbf{E}$ κινεί ρεύμα που φτιάχνει πεδίο κατά $-z$, σε κάθε αγωγό που περιβάλλει τον πυρήνα (3.11 slide 22). Και έξω από τον πυρήνα, όπου $\mathbf{B} = 0$, το $\mathbf{E}$ υπάρχει: έτσι δουλεύει το δευτερεύον του μετασχηματιστή.

---

## 5. $\nabla\cdot(\nabla\times) = 0$ → το ρεύμα μετατόπισης: πυκνωτής που φορτίζεται

**Η σύνδεση.** Πάρε την απόκλιση του νόμου του Ampère χωρίς τη διόρθωση του Maxwell. Επειδή $\nabla\cdot(\nabla\times\mathbf{B}) = 0$ ταυτοτικά:

$$0 = \nabla\cdot(\nabla\times\mathbf{B}) = \mu_0\nabla\cdot\mathbf{J}$$

Αυτό λέει ότι $\nabla\cdot\mathbf{J} = 0$ **πάντα**, που είναι λάθος. Σε έναν πυκνωτή που φορτίζεται, ρεύμα μπαίνει στον οπλισμό και δεν βγαίνει. Η **εξίσωση συνέχειας**, δηλαδή η διατήρηση του φορτίου, λέει $\nabla\cdot\mathbf{J} = -\partial\rho/\partial t$. Ο Maxwell πρόσθεσε τον όρο που λείπει. Από τον Gauss, $\rho = \epsilon_0\nabla\cdot\mathbf{E}$, άρα:

$$\nabla\cdot\left(\mathbf{J} + \epsilon_0\frac{\partial\mathbf{E}}{\partial t}\right) = 0 \quad\Rightarrow\quad \nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\epsilon_0\frac{\partial\mathbf{E}}{\partial t}$$

Η διόρθωση **δεν** μαντεύτηκε: την επιβάλλουν μια μαθηματική ταυτότητα και η διατήρηση του φορτίου.

**Πρόβλημα.** Πυκνωτής με κυκλικούς οπλισμούς ακτίνας $R = 5$ cm, σε απόσταση $d = 1$ mm, φορτίζεται με σταθερό ρεύμα $I = 2$ A. (α) Βρες το $\partial E/\partial t$ ανάμεσα στους οπλισμούς. (β) Βρες το $\mathbf{B}$ ανάμεσα στους οπλισμούς. (γ) Υπολόγισε τη ροή του διανύσματος Poynting από το πλάι του πυκνωτή και δείξε ότι είναι ίση με τον ρυθμό που αυξάνεται η ενέργειά του.

**Λύση.** (α) Το πεδίο ανάμεσα στους οπλισμούς είναι $E = \sigma/\epsilon_0 = Q/(\epsilon_0\pi R^2)$, άρα:

$$\frac{\partial E}{\partial t} = \frac{I}{\epsilon_0\pi R^2} \approx 2{,}9\times10^{13}\ \text{V/(m·s)}$$

(β) Ανάμεσα στους οπλισμούς $\mathbf{J} = 0$. Σε κύκλο ακτίνας $s < R$:

$$2\pi sB = \mu_0\epsilon_0\frac{\partial E}{\partial t}\pi s^2 = \mu_0 I\frac{s^2}{R^2} \quad\Rightarrow\quad B = \frac{\mu_0 I\,s}{2\pi R^2}$$

Στο χείλος $B(R) = \mu_0 I/(2\pi R) = 8\ \mu$T, **ακριβώς** όσο θα ήταν γύρω από το καλώδιο τροφοδοσίας στην ίδια απόσταση. Το «ρεύμα μετατόπισης» $\epsilon_0\,d\Phi_E/dt$ συνεχίζει το ρεύμα του καλωδίου μέσα από το κενό.

(γ) Στο χείλος ($s = R$), το $\mathbf{E}$ είναι κατά $\hat{\mathbf{z}}$ και το $\mathbf{B}$ κατά $\hat{\boldsymbol{\phi}}$. Άρα $\mathbf{S} = \mathbf{E}\times\mathbf{B}/\mu_0$ δείχνει κατά $-\hat{\mathbf{s}}$, δηλαδή **προς τα μέσα**:

$$|S| = \frac{EB}{\mu_0} = \frac{E}{\mu_0}\cdot\mu_0\epsilon_0\frac{R}{2}\frac{\partial E}{\partial t} = \frac{\epsilon_0 R}{2}E\frac{\partial E}{\partial t}$$

Πολλαπλασιάζουμε με την πλευρική επιφάνεια $2\pi R d$:

$$P_{\text{μέσα}} = \epsilon_0\pi R^2 d\,E\frac{\partial E}{\partial t} = \frac{d}{dt}\left(\frac{\epsilon_0E^2}{2}\cdot\pi R^2 d\right)$$

Η παρένθεση είναι η **ενέργεια του πεδίου** ($\tfrac12\epsilon_0E^2$ ανά μονάδα όγκου, επί τον όγκο). Η ενέργεια που αποθηκεύει ο πυκνωτής μπαίνει από το **πλάι**, μέσα από το διάκενο, και όχι από τα καλώδια ([Poynting](deep.html?id=em-poynting)). Είναι η εικόνα του πεδίου για το $W = \tfrac12 CV^2$ που θα δούμε στο 3.09.

---

## 6. $\nabla\times\nabla\times$ → κύματα: επίπεδο κύμα στα 125 MHz

**Η σύνδεση.** Στο κενό ($\rho = 0$, $\mathbf{J} = 0$) πάρε τον στροβιλισμό του νόμου του Faraday και χρησιμοποίησε την ταυτότητα:

$$\nabla\times(\nabla\times\mathbf{E}) = \nabla(\nabla\cdot\mathbf{E}) - \nabla^2\mathbf{E}$$

Ο πρώτος όρος είναι μηδέν από τον Gauss ($\nabla\cdot\mathbf{E} = 0$). Το δεξί μέλος του Faraday γίνεται, με τον Ampère–Maxwell:

$$-\frac{\partial}{\partial t}(\nabla\times\mathbf{B}) = -\mu_0\epsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2}$$

Άρα:

$$\nabla^2\mathbf{E} = \mu_0\epsilon_0\frac{\partial^2\mathbf{E}}{\partial t^2}$$

Είναι κυματική εξίσωση με ταχύτητα $1/\sqrt{\mu_0\epsilon_0}$. Και οι τέσσερις εξισώσεις χρειάστηκαν, και η ταυτότητα του διπλού στροβιλισμού τις έδεσε.

**Πρόβλημα.** Δοκίμασε τη λύση $\mathbf{E} = E_0\cos(kz - \omega t)\,\hat{\mathbf{x}}$. (α) Βρες το $\mathbf{B}$ από τον Faraday. (β) Τι επιβάλλει ο Ampère–Maxwell; (γ) Έλεγξε τους δύο νόμους του Gauss. (δ) Για VHF 125 MHz με $E_0 = 1$ V/m, βρες τα $k$, $\lambda$, $B_0$ και την ένταση.

**Λύση.** (α) Το $\mathbf{E}$ έχει μόνο $x$-συνιστώσα και εξαρτάται μόνο από το $z$, οπότε από τον στροβιλισμό μένει μόνο:

$$(\nabla\times\mathbf{E})_y = \frac{\partial E_x}{\partial z} = -kE_0\sin(kz - \omega t)$$

Ο Faraday δίνει $\partial B_y/\partial t = kE_0\sin(kz - \omega t)$. Ολοκληρώνουμε στον χρόνο:

$$\mathbf{B} = \frac{k}{\omega}E_0\cos(kz - \omega t)\,\hat{\mathbf{y}}$$

Το $\mathbf{B}$ είναι **κάθετο** στο $\mathbf{E}$ και **σε φάση** μαζί του.

(β) $(\nabla\times\mathbf{B})_x = -\partial B_y/\partial z = \frac{k^2}{\omega}E_0\sin(kz - \omega t)$. Από την άλλη, $\mu_0\epsilon_0\,\partial E_x/\partial t = \mu_0\epsilon_0\,\omega E_0\sin(kz - \omega t)$. Για να είναι ίσα:

$$\frac{k^2}{\omega} = \mu_0\epsilon_0\omega \quad\Rightarrow\quad \frac{\omega}{k} = \frac{1}{\sqrt{\mu_0\epsilon_0}} = c, \qquad \frac{E_0}{B_0} = \frac{\omega}{k} = c$$

(γ) $\nabla\cdot\mathbf{E} = \partial E_x/\partial x = 0$ ✓ και $\nabla\cdot\mathbf{B} = \partial B_y/\partial y = 0$ ✓. Το κύμα είναι **εγκάρσιο**: ούτε το $\mathbf{E}$ ούτε το $\mathbf{B}$ έχουν συνιστώσα στη διεύθυνση διάδοσης $z$. Αν δοκιμάσεις $\mathbf{E} = E_0\cos(kz - \omega t)\hat{\mathbf{z}}$, ο Gauss δίνει $\nabla\cdot\mathbf{E} \neq 0$ χωρίς φορτία: δεν επιτρέπεται.

(δ)

$$k = \frac{2\pi f}{c} = 2{,}62\ \text{rad/m}, \qquad \lambda = 2{,}40\ \text{m}, \qquad B_0 = \frac{E_0}{c} = 3{,}3\ \text{nT}$$

$$I = \frac{E_0^2}{2\mu_0c} = 1{,}3\ \text{mW/m}^2$$

Ένα σήμα VHF που ο δέκτης ακούει καθαρά έχει συνήθως πεδίο από μV/m έως mV/m, δηλαδή μία έως έξι τάξεις μεγέθους κάτω από αυτό το παράδειγμα. Το λ των 2,4 m είναι αυτό που κάνει την [κεραία](deep.html?id=em-antennas) VHF μήκους περίπου 60 cm.

---

## Παράρτημα: απόκλιση, στροβιλισμός, λαπλασιανή σε καμπυλόγραμμες συντεταγμένες

**Κυλινδρικές** $(s, \phi, z)$:

$$\nabla\cdot\mathbf{F} = \frac{1}{s}\frac{\partial}{\partial s}(sF_s) + \frac{1}{s}\frac{\partial F_\phi}{\partial\phi} + \frac{\partial F_z}{\partial z}$$

$$\nabla\times\mathbf{F} = \left(\frac{1}{s}\frac{\partial F_z}{\partial\phi} - \frac{\partial F_\phi}{\partial z}\right)\hat{\mathbf{s}} + \left(\frac{\partial F_s}{\partial z} - \frac{\partial F_z}{\partial s}\right)\hat{\boldsymbol{\phi}} + \frac{1}{s}\left(\frac{\partial(sF_\phi)}{\partial s} - \frac{\partial F_s}{\partial\phi}\right)\hat{\mathbf{z}}$$

$$\nabla^2 f = \frac{1}{s}\frac{\partial}{\partial s}\left(s\frac{\partial f}{\partial s}\right) + \frac{1}{s^2}\frac{\partial^2 f}{\partial\phi^2} + \frac{\partial^2 f}{\partial z^2}$$

**Σφαιρικές** $(r, \theta, \phi)$:

$$\nabla\cdot\mathbf{F} = \frac{1}{r^2}\frac{\partial}{\partial r}(r^2F_r) + \frac{1}{r\sin\theta}\frac{\partial}{\partial\theta}(\sin\theta\,F_\theta) + \frac{1}{r\sin\theta}\frac{\partial F_\phi}{\partial\phi}$$

$$\nabla^2 f = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial f}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial f}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 f}{\partial\phi^2}$$

Ο στροβιλισμός σε σφαιρικές υπάρχει στο εσώφυλλο του Griffiths. Στα παραδείγματα εδώ χρειάστηκε μόνο ο ακτινικός όρος της απόκλισης και ο $z$-όρος του κυλινδρικού στροβιλισμού. Αυτό είναι το «μυστικό» των συμμετρικών προβλημάτων: η συμμετρία μηδενίζει όλους τους άλλους όρους.

---

**Για παραπέρα διάβασμα:**
- Griffiths κεφ. 2 (Gauss, δυναμικό), κεφ. 5 (Ampère), κεφ. 7 (Faraday, ρεύμα μετατόπισης), κεφ. 9 (κύματα). Τα προβλήματα στο τέλος κάθε κεφαλαίου είναι η φυσική συνέχεια αυτού του ενθέτου.
- Schey, *Div, Grad, Curl, and All That*: κάθε τελεστής «παράγεται» από ένα φυσικό πρόβλημα, με λυμένες ασκήσεις.
- Feynman, τόμος II κεφ. 18 (*The Maxwell Equations*) και κεφ. 23 (κοιλότητες), για το πεδίο στον πυκνωτή σε υψηλές συχνότητες.
