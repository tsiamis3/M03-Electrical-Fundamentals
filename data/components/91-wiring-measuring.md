# ctl | Wiring, protection and measurement | Καλωδίωση, προστασία και μέτρηση
What carries the current, what controls it, and what tells you how much there is. || Τι μεταφέρει το ρεύμα, τι το ελέγχει, και τι σου λέει πόσο είναι.

## wire | Wire and cable (AWG) | Σύρμα και καλώδιο (AWG)
lesson: L09
words: American wire gauge; wire gauge; wire size
abbr: AWG
photo: Stranded lamp wire.jpg ; Scott Ehardt ; Public domain
diagram: l09/awg-scale.svg
wiki: American wire gauge
what: The path of the current. Its thickness is given by a gauge number, AWG. || Ο δρόμος του ρεύματος. Το πάχος του δίνεται με έναν αριθμό, AWG.
how: A thicker wire has less resistance, so it heats less and loses less voltage. || Το πιο χοντρό σύρμα έχει μικρότερη αντίσταση, άρα ζεσταίνεται λιγότερο και χάνει λιγότερη τάση.
spot: A large AWG number means a thin wire. || Μεγάλος αριθμός AWG σημαίνει λεπτό σύρμα.
use: Everywhere. Stranded cable, as in the photo, bends without breaking. || Παντού. Το πολύκλωνο καλώδιο, όπως στη φωτογραφία, λυγίζει χωρίς να σπάει.
care: Never replace a wire with a thinner one (a higher AWG number). || Μην αντικαθιστάς ποτέ καλώδιο με πιο λεπτό (μεγαλύτερο αριθμό AWG).
fun: Wire is made thinner by pulling it through smaller and smaller dies. More pulls gave a higher number. || Το σύρμα λεπταίνει τραβώντας το από όλο και μικρότερες μήτρες. Περισσότερα τραβήγματα έδιναν μεγαλύτερο αριθμό.
num: 3 numbers lower || 3 αριθμοί κάτω || ≈ 2 × A
num: 10 numbers lower || 10 αριθμοί κάτω || ≈ 10 × A
rel: busbar, fuse

## busbar | Bus bar | Ζυγός (bus bar)
lesson: L09, L08
words: bus bar; busbar; L08=bus
photo: Busbar in an LT panel.png ; Goldflakes ; CC BY-SA 4.0
wiki: Busbar
what: A thick metal bar that shares the power out to many circuits. || Χοντρή μεταλλική μπάρα που μοιράζει την ισχύ σε πολλά κυκλώματα.
how: All the loads are connected to it in parallel, so they all get the same voltage. || Όλα τα φορτία συνδέονται πάνω της παράλληλα, οπότε παίρνουν όλα την ίδια τάση.
spot: Flat metal bars, usually behind a distribution or breaker panel. || Επίπεδες μεταλλικές μπάρες, συνήθως πίσω από πίνακα διανομής ή ασφαλειών.
use: Main bus, essential bus, battery bus. || Κύριος ζυγός, βασικός ζυγός, ζυγός μπαταρίας.
care: Bare bars are live. A dropped spanner across them can mean thousands of amperes. || Οι γυμνές μπάρες είναι υπό τάση. Ένα κλειδί που θα πέσει πάνω τους μπορεί να σημαίνει χιλιάδες αμπέρ.
fun: "Bus" comes from the Latin omnibus, "for all": the same word as the bus you ride. || Το «bus» βγαίνει από το λατινικό omnibus, «για όλους»: η ίδια λέξη με το λεωφορείο.
num: Loads || Φορτία || in parallel || παράλληλα
rel: wire, circuit-breaker

## switch | Switch | Διακόπτης
lesson: L27
words: single-pole double-throw; double-pole double-throw; διακόπτης; διακόπτη; διακόπτες; διακοπτών
photo: Switches-electrical.agr.jpg ; Arnold Reinhold ; CC BY-SA 3.0
wiki: Switch
elwiki: Διακόπτης
what: Opens and closes a circuit by hand. || Ανοίγει και κλείνει ένα κύκλωμα με το χέρι.
how: Poles are how many circuits it switches. Throws are how many positions it can connect each one to. || Οι πόλοι (poles) είναι πόσα κυκλώματα αλλάζει. Οι θέσεις (throws) είναι σε πόσα σημεία μπορεί να συνδέσει το καθένα.
spot: Count the terminals: 2 = SPST, 3 = SPDT, 6 = DPDT. || Μέτρα τους ακροδέκτες: 2 = SPST, 3 = SPDT, 6 = DPDT.
use: Cockpit panels. A DPDT switch can reverse a DC motor. || Πάνελ πιλοτηρίου. Ένας διακόπτης DPDT μπορεί να αλλάξει φορά σε κινητήρα DC.
care: The same switch is usually rated lower for DC than for AC, because the DC arc is harder to put out. || Ο ίδιος διακόπτης έχει συνήθως μικρότερο όριο σε DC από ό,τι σε AC, γιατί το τόξο του DC σβήνει δυσκολότερα.
fun: An open switch has no current, but it has the full source voltage across it. || Ο ανοιχτός διακόπτης δεν έχει ρεύμα, αλλά έχει όλη την τάση της πηγής στα άκρα του.
num: SPDT || SPDT || 1 pole, 2 throws || 1 πόλος, 2 θέσεις
num: DPDT || DPDT || 2 poles, 2 throws || 2 πόλοι, 2 θέσεις
rel: relay, circuit-breaker

## fuse | Fuse | Ασφάλεια (τηκτή)
lesson: L28
words: fuse
photo: Tektronixoscilloscope442backfuse-ccbysawikipedia.jpg ; DeltaFalcon ; CC BY-SA 3.0
wiki: Fuse (electrical)
elwiki: Ηλεκτρική ασφάλεια
what: A thin wire that melts on purpose before the cable does. || Ένα λεπτό σύρμα που λιώνει επίτηδες πριν λιώσει το καλώδιο.
how: Too much current heats it (I²R) until it melts and opens the circuit. || Το υπερβολικό ρεύμα το ζεσταίνει (I²R) μέχρι να λιώσει και να ανοίξει το κύκλωμα.
spot: A small glass or ceramic tube with metal caps and a rating in amperes. || Μικρός γυάλινος ή κεραμικός σωλήνας με μεταλλικά άκρα και τιμή σε αμπέρ.
use: Protects the wiring. Always in series with what it protects. || Προστατεύει την καλωδίωση. Πάντα σε σειρά με αυτό που προστατεύει.
care: Replace it only with the same rating. A blown fuse means a short or an accidental ground: find it first. || Αντικατάστησέ τη μόνο με ίδια τιμή. Καμένη ασφάλεια σημαίνει βραχυκύκλωμα ή τυχαία γείωση: βρες το πρώτα.
fun: It protects the wire, not you: a deadly shock needs far less current than a household fuse lets through. || Προστατεύει το καλώδιο, όχι εσένα: μια θανατηφόρα ηλεκτροπληξία θέλει πολύ λιγότερο ρεύμα από όσο αφήνει μια οικιακή ασφάλεια.
num: Can be reset || Επαναφέρεται || ✗
rel: circuit-breaker, wire

## circuit-breaker | Circuit breaker | Αυτόματος διακόπτης (circuit breaker)
lesson: L20
words: circuit breaker
photo: Jtecul.jpg ; see the file page ; CC BY-SA 3.0 ; A household type. In aircraft they are usually small push-pull buttons || Οικιακού τύπου. Στα αεροσκάφη είναι συνήθως μικρά κουμπιά που πετάγονται έξω
wiki: Circuit breaker
what: A switch that opens by itself when the current is too high, and can be reset. || Διακόπτης που ανοίγει μόνος του όταν το ρεύμα είναι πολύ μεγάλο, και επαναφέρεται.
how: A strip that bends with heat, or an electromagnet, releases a spring that opens the contacts. || Ένα έλασμα που λυγίζει με τη ζέστη, ή ένας ηλεκτρομαγνήτης, απελευθερώνει ένα ελατήριο που ανοίγει τις επαφές.
spot: In the cockpit: rows of small buttons marked with their rating in amperes. || Στο πιλοτήριο: σειρές από μικρά κουμπιά με την τιμή τους σε αμπέρ.
use: Protection of aircraft wiring. || Προστασία της καλωδίωσης αεροσκάφους.
care: If it has popped, something caused it. Do not keep resetting it, and never hold it in. || Αν πετάχτηκε, κάτι το προκάλεσε. Μην το επαναφέρεις ξανά και ξανά, και μην το κρατάς ποτέ πατημένο.
fun: AC is easier to interrupt than DC: the current passes through zero by itself, and the arc goes out. || Το AC διακόπτεται ευκολότερα από το DC: το ρεύμα περνά μόνο του από το μηδέν, και το τόξο σβήνει.
num: Can be reset || Επαναφέρεται || ✓
rel: fuse, switch, busbar

## voltage-regulator | Voltage regulator | Ρυθμιστής τάσης
lesson: L26, L31
words: voltage regulator; ρυθμιστ* τάσης
diagram: l26/shunt.png ; It does the job of the field rheostat, automatically || Κάνει αυτόματα τη δουλειά του ροοστάτη διέγερσης
wiki: Voltage regulator
what: The device that keeps a generator's voltage steady when load and speed change. || Η συσκευή που κρατά σταθερή την τάση μιας γεννήτριας όταν αλλάζουν φορτίο και στροφές.
how: It senses the output. If it drops, it gives more field current, and if it rises, less. || Παρακολουθεί την έξοδο. Αν πέσει, δίνει περισσότερο ρεύμα διέγερσης, και αν ανέβει, λιγότερο.
spot: On a DC generator it is wired to the field terminal (A). || Στη γεννήτρια DC συνδέεται στον ακροδέκτη διέγερσης (A).
use: Aircraft generators, DC and AC. || Γεννήτριες αεροσκάφους, DC και AC.
care: Voltage too high overcharges the battery, too low leaves it flat. || Πολύ υψηλή τάση υπερφορτίζει την μπαταρία, πολύ χαμηλή την αφήνει άδεια.
fun: Early ones were a vibrating relay that opened and closed the field circuit many times a second. || Οι παλιοί ήταν ένα παλλόμενο ρελέ που ανοιγόκλεινε το κύκλωμα διέγερσης πολλές φορές το δευτερόλεπτο.
num: Controls || Ρυθμίζει || field current || ρεύμα διέγερσης
rel: dc-generator, brushless-generator, rheostat

## rectifier | Rectifier (diodes) | Ανορθωτής (δίοδοι)
lesson: L31, L23
words: rectifier; bridge rectifier; ανορθωτ*
photo: Brueckengleichrichter IMGP5380.jpg ; Smial ; CC BY-SA 2.0 de ; Bridge rectifiers || Γέφυρες ανόρθωσης
diagram: l31/rectifier-unit.png ; A three-phase bridge of six diodes || Τριφασική γέφυρα με έξι διόδους
wiki: Rectifier
what: Turns AC into DC with diodes, one-way valves for current. || Κάνει το AC σε DC με διόδους, βαλβίδες μίας κατεύθυνσης για το ρεύμα.
how: Each diode conducts in one direction only. A bridge of them guides every half-wave the same way. || Κάθε δίοδος άγει μόνο προς μία κατεύθυνση. Μια γέφυρα από αυτές οδηγεί κάθε ημιπερίοδο προς την ίδια φορά.
spot: A small block with four legs: two marked ~ and two marked + and −. || Μικρό κομμάτι με τέσσερα ποδαράκια: δύο με ~ και δύο με + και −.
use: Power supplies, brushless generators, transformer-rectifier units (TRU). || Τροφοδοτικά, γεννήτριες χωρίς ψήκτρες, μονάδες μετασχηματιστή-ανορθωτή (TRU).
care: The output is bumpy. For smooth DC add a filter. || Η έξοδος είναι κυματιστή. Για λείο DC θέλει φίλτρο.
fun: A commutator does the same job mechanically. || Ο συλλέκτης κάνει την ίδια δουλειά μηχανικά.
num: Single-phase bridge || Μονοφασική γέφυρα || 4 diodes || 4 δίοδοι
num: Three-phase bridge || Τριφασική γέφυρα || 6 diodes || 6 δίοδοι
rel: capacitor-filter, commutator, rectifier-unit

## multimeter | Multimeter | Πολύμετρο
lesson: L09, L15
words: multimeter; voltmeter; ammeter; ohmmeter; πολύμετρ*; βολτόμετρ*; αμπερόμετρ*
photo: YX360TRF(Sanwa).JPG ; KZang ; CC BY-SA 3.0
diagram: l09/ohm.svg ; Ammeter in series, voltmeter in parallel || Αμπερόμετρο σε σειρά, βολτόμετρο παράλληλα
wiki: Multimeter
elwiki: Πολύμετρο
what: Voltmeter, ammeter and ohmmeter in one instrument. || Βολτόμετρο, αμπερόμετρο και ωμόμετρο σε ένα όργανο.
how: Voltage is measured across a component, current through it, and resistance with the power off. || Η τάση μετριέται στα άκρα του εξαρτήματος, το ρεύμα μέσα από αυτό, και η αντίσταση με σβηστή τροφοδοσία.
spot: Two probes, red and black, and a selector. || Δύο ακροδέκτες, κόκκινος και μαύρος, και ένας επιλογέας.
use: The first tool for finding an electrical fault. || Το πρώτο εργαλείο για να βρεις μια ηλεκτρική βλάβη.
care: Never measure voltage with the red lead in the A socket: it is a short circuit. || Ποτέ μη μετράς τάση με τον κόκκινο ακροδέκτη στην υποδοχή A: είναι βραχυκύκλωμα.
fun: On the ohms range you can measure your own skin: hold the probes and squeeze harder to see it drop. || Στην κλίμακα ohm μπορείς να μετρήσεις το δέρμα σου: κράτα τους ακροδέκτες και σφίξε για να τη δεις να πέφτει.
num: Voltmeter || Βολτόμετρο || parallel, high Ω || παράλληλα, μεγάλη Ω
num: Ammeter || Αμπερόμετρο || series, low Ω || σε σειρά, μικρή Ω
rel: clamp-meter, galvanometer

## clamp-meter | Clamp-on ammeter | Αμπεροτσιμπίδα
lesson: L31
words: clip-on current-transformer ammeter; clamp meter; αμπεροτσιμπίδ*
photo: Clampmeter Fluke 337.jpg ; Harke ; Public domain
wiki: Current clamp
what: An ammeter that measures without cutting the wire: you just close its jaws around it. || Αμπερόμετρο που μετρά χωρίς να κόψεις το καλώδιο: απλώς κλείνεις τη δαγκάνα γύρω του.
how: The jaws are a current transformer, and the wire is its primary. || Η δαγκάνα είναι μετασχηματιστής ρεύματος, και το καλώδιο είναι το πρωτεύον.
spot: A meter with a claw on top. || Όργανο με μια δαγκάνα στην κορυφή.
use: Checking alternator output and motor currents. || Έλεγχος εξόδου εναλλακτήρα και ρευμάτων κινητήρων.
care: Clamp one conductor only. Around a cable that holds both supply and return it reads about zero. || Πιάσε μόνο έναν αγωγό. Γύρω από καλώδιο που έχει και πηγαιμό και επιστροφή δείχνει περίπου μηδέν.
fun: The transformer type sees only AC. Models that measure DC use a Hall sensor. || Ο τύπος με μετασχηματιστή βλέπει μόνο AC. Όσες μετρούν DC έχουν αισθητήρα Hall.
num: Breaks the circuit || Διακόπτει το κύκλωμα || ✗
rel: current-transformer, multimeter

## galvanometer | Galvanometer | Γαλβανόμετρο
lesson: L10
words: galvanometer; γαλβανόμετρ*
photo: A moving coil galvanometer. Wellcome M0016397.jpg ; Wellcome Collection ; CC BY 4.0
wiki: Galvanometer
elwiki: Γαλβανόμετρο
what: A very sensitive meter that shows tiny currents and their direction. || Πολύ ευαίσθητο όργανο που δείχνει μικροσκοπικά ρεύματα και τη φορά τους.
how: A small coil sits in a magnet's field. Current turns it, like a motor held back by a spring. || Ένα μικρό πηνίο βρίσκεται στο πεδίο ενός μαγνήτη. Το ρεύμα το στρίβει, σαν κινητήρας που τον κρατά ελατήριο.
spot: Often a needle with zero in the middle of the scale. || Συχνά μια βελόνα με το μηδέν στη μέση της κλίμακας.
use: Finding the balance of a Wheatstone bridge. || Εύρεση της ισορροπίας σε γέφυρα Wheatstone.
care: Too much current bends the needle or burns the coil. || Πολύ ρεύμα στραβώνει τη βελόνα ή καίει το πηνίο.
fun: It is named after Luigi Galvani, who made frogs' legs twitch with two metals. || Πήρε το όνομά του από τον Luigi Galvani, που έκανε πόδια βατράχων να κουνιούνται με δύο μέταλλα.
num: Balanced bridge || Γέφυρα σε ισορροπία || 0
rel: wheatstone, multimeter
