# acm | AC machines | Μηχανές AC
Generators and motors for alternating current. Most have no commutator, and many have no brushes at all. || Γεννήτριες και κινητήρες για εναλλασσόμενο ρεύμα. Οι περισσότερες δεν έχουν συλλέκτη, και πολλές δεν έχουν καθόλου ψήκτρες.

## alternator | Alternator (AC generator) | Εναλλακτήρας (γεννήτρια AC)
lesson: L31
words: alternator; AC generator; εναλλακτήρ*; γεννήτρι* AC
diagram: l31/revolving-field.png
diagram: l31/three-phase.png ; Three windings, three voltages 120° apart || Τρία τυλίγματα, τρεις τάσεις με διαφορά 120°
photo: Murray Alternator with Belt-Driven Exciter.jpg ; Unknown author ; Public domain ; An early alternator with a separate exciter driven by a belt || Παλιός εναλλακτήρας με χωριστή διεγέρτρια που κινείται με ιμάντα
wiki: Alternator
elwiki: Ηλεκτρική γεννήτρια
what: A generator that gives alternating current, usually three-phase. || Γεννήτρια που δίνει εναλλασσόμενο ρεύμα, συνήθως τριφασικό.
how: A magnet (the field) turns inside fixed windings, and each passing pair of poles makes one cycle. || Ένας μαγνήτης (το πεδίο) γυρίζει μέσα σε σταθερά τυλίγματα, και κάθε ζευγάρι πόλων που περνά δίνει έναν κύκλο.
spot: The thick output cables come from the fixed part, not from brushes. || Τα χοντρά καλώδια εξόδου βγαίνουν από το σταθερό μέρος, όχι από ψήκτρες.
use: Main power of large aircraft. || Κύρια ισχύς μεγάλων αεροσκαφών.
care: Its speed sets the frequency, so a constant 400 Hz needs a constant speed. || Οι στροφές ορίζουν τη συχνότητα, οπότε για σταθερά 400 Hz θέλει σταθερές στροφές.
fun: 400 Hz is used because transformers and motors come out much smaller and lighter than at 50 Hz. || Τα 400 Hz χρησιμοποιούνται γιατί μετασχηματιστές και κινητήρες βγαίνουν πολύ μικρότεροι και ελαφρύτεροι από ό,τι στα 50 Hz.
num: Frequency || Συχνότητα || f = P × N / 120
num: 4 poles, 400 Hz || 4 πόλοι, 400 Hz || 12 000 rpm
rel: brushless-generator, csd, slip-rings

## slip-rings | Slip rings | Δακτυλίδια ολίσθησης
lesson: L25, L31
words: slip ring; δακτυλίδι* ολίσθησης
photo: Sliprings annotated.jpg ; Wtshymanski ; CC BY-SA 3.0
diagram: l25/elementary.jpg
wiki: Slip ring
what: Smooth, unbroken metal rings that carry current to or from a rotating part. || Λείοι, ολόκληροι μεταλλικοί δακτύλιοι που περνούν ρεύμα προς ή από ένα περιστρεφόμενο μέρος.
how: Each ring is joined to one end of the winding, and a brush stays on it all the time. Nothing is switched. || Κάθε δακτύλιος ενώνεται με μία άκρη του τυλίγματος, και μια ψήκτρα μένει πάνω του συνέχεια. Δεν γίνεται καμία εναλλαγή.
spot: Whole rings. If it is cut into segments, it is a commutator. || Ολόκληροι δακτύλιοι. Αν είναι κομμένοι σε τμήματα, είναι συλλέκτης.
use: Feeding the rotating field of alternators and synchronous motors. || Τροφοδοσία του περιστρεφόμενου πεδίου σε εναλλακτήρες και σύγχρονους κινητήρες.
care: Keep them clean and smooth. At high voltage arc-over is a continual risk. || Κράτα τα καθαρά και λεία. Σε υψηλή τάση υπάρχει πάντα κίνδυνος τόξου.
fun: Rotating radar antennas and many wind turbines need them too. || Τα χρειάζονται και οι περιστρεφόμενες κεραίες ραντάρ και πολλές ανεμογεννήτριες.
num: Slip rings give || Τα δακτυλίδια δίνουν || AC
num: A commutator gives || Ο συλλέκτης δίνει || DC
rel: commutator, brushes, alternator

## brushless-generator | Brushless AC generator | Γεννήτρια AC χωρίς ψήκτρες
lesson: L31
words: brushless generator; brushless AC generator; brushless alternator; brushless machine; L31=brushless
diagram: l31/revolving-field.png ; The main generator: rotating field, fixed armature || Η κύρια γεννήτρια: περιστρεφόμενο πεδίο, σταθερό τύμπανο
wiki: Excitation (magnetic)
what: The generator of modern airliners: three machines on one shaft and no sliding contacts. || Η γεννήτρια των σύγχρονων αεροσκαφών: τρεις μηχανές σε έναν άξονα και καμία συρόμενη επαφή.
how: An exciter makes AC on the shaft, rectifiers inside the shaft turn it into DC, and that DC feeds the main rotating field. || Μια διεγέρτρια φτιάχνει AC πάνω στον άξονα, ανορθωτές μέσα στον άξονα το κάνουν DC, και αυτό τροφοδοτεί το κύριο περιστρεφόμενο πεδίο.
spot: No brush covers. Some are oil-cooled, with oil from the constant speed drive. || Δεν έχει καπάκια ψηκτρών. Κάποιες ψύχονται με λάδι από τη μονάδα σταθερών στροφών.
use: Main generators of large aircraft, 115/200 V, 400 Hz. || Κύριες γεννήτριες μεγάλων αεροσκαφών, 115/200 V, 400 Hz.
care: A failed diode in the shaft cannot be seen from outside: it shows up in the output. || Μια καμένη δίοδος στον άξονα δεν φαίνεται απ' έξω: τη δείχνει η έξοδος.
fun: Ordinary carbon brushes wear very fast in the thin, dry air at altitude. Here there is nothing to wear. || Οι κοινές ψήκτρες άνθρακα φθείρονται πολύ γρήγορα στον αραιό, ξηρό αέρα του ύψους. Εδώ δεν υπάρχει τίποτα να φθαρεί.
num: 6 poles, 8 000 rpm || 6 πόλοι, 8 000 rpm || 400 Hz
num: Example rating || Παράδειγμα ισχύος || 31.5 kVA
rel: alternator, csd, rectifier, voltage-regulator

## rectifier-unit | Alternator-rectifier unit | Μονάδα εναλλακτήρα-ανορθωτή
lesson: L31
words: alternator rectifier unit; alternator-rectifier
diagram: l31/rectifier-unit.png
wiki: Alternator
what: An alternator with a built-in rectifier: AC inside, DC at the terminals. || Εναλλακτήρας με ενσωματωμένο ανορθωτή: μέσα AC, στους ακροδέκτες DC.
how: Six diodes turn the three-phase AC into almost smooth DC. || Έξι δίοδοι μετατρέπουν το τριφασικό AC σε σχεδόν λείο DC.
spot: Sometimes called a "DC generator", but it has no commutator. || Μερικές φορές λέγεται «γεννήτρια DC», αλλά δεν έχει συλλέκτη.
use: Aircraft under 12 500 lb. || Αεροσκάφη κάτω από 12 500 lb.
care: It needs the battery to start its field. With a completely flat battery it may not come on line. || Χρειάζεται την μπαταρία για να ξεκινήσει το πεδίο. Με τελείως άδεια μπαταρία μπορεί να μην αρχίσει να παράγει.
fun: A car alternator works in the same way. || Ο εναλλακτήρας του αυτοκινήτου δουλεύει με τον ίδιο τρόπο.
num: Output || Έξοδος || 26–29 V DC, 125 A
num: Diodes || Δίοδοι || 6
rel: alternator, rectifier

## csd | Constant speed drive (CSD) | Μονάδα σταθερών στροφών (CSD)
lesson: L31
words: constant speed drive; CSD
photo: Constant Speed Drive for Boeing 727, Sundstrand Corporation - Museum of Science and Industry (Chicago) - DSC06323.JPG ; Daderot ; CC0 ; CSD of a Boeing 727 || CSD από Boeing 727
wiki: Constant-speed drive
what: An automatic drive between engine and generator that keeps the generator speed constant. || Αυτόματη μετάδοση ανάμεσα σε κινητήρα και γεννήτρια που κρατά σταθερές τις στροφές της γεννήτριας.
how: Hydraulic units add or subtract speed as the engine speeds up and slows down. || Υδραυλικές μονάδες προσθέτουν ή αφαιρούν στροφές καθώς ο κινητήρας ανεβοκατεβάζει.
spot: A complex housing with oil lines, between the engine gearbox and the generator. || Πολύπλοκο κέλυφος με σωληνώσεις λαδιού, ανάμεσα στο κιβώτιο του κινητήρα και τη γεννήτρια.
use: Aircraft with a constant 400 Hz supply. || Αεροσκάφη με σταθερά 400 Hz.
care: If it is disconnected in flight, it can normally be reconnected only on the ground. || Αν αποσυνδεθεί στην πτήση, συνήθως επανασυνδέεται μόνο στο έδαφος.
fun: CSD and generator in one housing is an IDG. The 787 has neither and lets the frequency vary. || CSD και γεννήτρια σε ένα κέλυφος λέγεται IDG. Το 787 δεν έχει κανένα από τα δύο και αφήνει τη συχνότητα να αλλάζει.
num: Purpose || Σκοπός || constant 400 Hz || σταθερά 400 Hz
rel: alternator, brushless-generator

## induction-motor | Three-phase induction motor | Τριφασικός επαγωγικός κινητήρας
lesson: L32
words: induction motor; επαγωγικ* κινητήρ*
photo: Silniki by Zureks.jpg ; Zureks ; CC BY-SA 3.0
diagram: l32/rotating-field.png
wiki: Induction motor
what: The workhorse of AC: a motor with no brushes and no wires to the rotor. || Το άλογο της δουλειάς στο AC: κινητήρας χωρίς ψήκτρες και χωρίς καλώδια στον ρότορα.
how: Three phases make a rotating field. It induces currents in the rotor and drags it along. || Οι τρεις φάσεις φτιάχνουν στρεφόμενο πεδίο. Αυτό επάγει ρεύματα στον ρότορα και τον παρασύρει.
spot: A nameplate speed slightly below a round number: 1 750 instead of 1 800 rpm. || Στροφές στην πινακίδα λίγο κάτω από στρογγυλό αριθμό: 1 750 αντί για 1 800 rpm.
use: Hydraulic pumps, flaps, landing gear, starters. || Υδραυλικές αντλίες, flaps, σκέλη, εκκινητές.
care: With one phase lost it keeps running at about one third of its power, but it will not start: it growls. || Αν χαθεί μία φάση, συνεχίζει με περίπου το ένα τρίτο της ισχύος, αλλά δεν ξεκινά: μουγκρίζει.
fun: To reverse it, swap any two of the three leads. || Για να γυρίσει ανάποδα, αλλάζεις θέση σε δύο οποιαδήποτε από τα τρία καλώδια.
num: 1 750 of 1 800 rpm || 1 750 από 1 800 rpm || slip 2.78 % || ολίσθηση 2.78 %
rel: squirrel-cage, synchronous-motor

## squirrel-cage | Squirrel-cage rotor | Ρότορας κλωβού
lesson: L32
words: squirrel cage rotor; squirrel cage; κλωβού
photo: Wirnik by Zureks.jpg ; Zureks ; CC BY-SA 3.0
diagram: l32/squirrel-cage.png
wiki: Squirrel-cage rotor
what: The rotor of an induction motor: bars joined by a ring at each end. || Ο ρότορας του επαγωγικού κινητήρα: ράβδοι ενωμένες με έναν δακτύλιο σε κάθε άκρη.
how: The rotating field induces large currents in the shorted bars, and the field pushes on those currents. || Το στρεφόμενο πεδίο επάγει μεγάλα ρεύματα στις βραχυκυκλωμένες ράβδους, και σπρώχνει αυτά τα ρεύματα.
spot: A smooth iron cylinder with a metal ring, often with fan blades, at each end. || Λείος σιδερένιος κύλινδρος με μεταλλικό δακτύλιο, συχνά με πτερύγια, σε κάθε άκρη.
use: Induction motors, and as a starting winding in synchronous motors. || Επαγωγικοί κινητήρες, και ως τύλιγμα εκκίνησης σε σύγχρονους κινητήρες.
care: A cracked bar can cause vibration and a pulsing hum. || Μια ραγισμένη ράβδος μπορεί να δώσει κραδασμούς και παλλόμενο βόμβο.
fun: Take away the iron and the bars and rings look like a hamster wheel. || Αν βγάλεις το σίδερο, οι ράβδοι και οι δακτύλιοι μοιάζουν με ρόδα για χάμστερ.
num: Connections to it || Συνδέσεις || none || καμία
rel: induction-motor

## shaded-pole | Shaded-pole motor | Κινητήρας με βραχυκυκλωμένους πόλους
lesson: L32
words: shaded pole motor; shaded pole
photo: Shaded pole motor.jpg ; Meggar ; CC BY-SA 3.0
diagram: l32/shaded-pole.png
wiki: Shaded-pole motor
what: A very simple and cheap single-phase motor, for small fans. || Ένας πολύ απλός και φτηνός μονοφασικός κινητήρας, για μικρούς ανεμιστήρες.
how: A copper ring on part of each pole delays the flux there, so the field seems to sweep across the pole. || Ένας χάλκινος δακτύλιος σε μέρος κάθε πόλου καθυστερεί εκεί τη ροή, οπότε το πεδίο μοιάζει να σαρώνει τον πόλο.
spot: One coil on an iron frame and thick copper rings beside the rotor. || Ένα πηνίο σε σιδερένιο πλαίσιο και χοντροί χάλκινοι δακτύλιοι δίπλα στον ρότορα.
use: Small cooling fans. || Μικροί ανεμιστήρες ψύξης.
care: Very low starting torque, and it cannot be reversed. || Πολύ μικρή ροπή εκκίνησης, και δεν αλλάζει φορά.
fun: Many bathroom fans have one. || Πολλοί εξαεριστήρες μπάνιου έχουν έναν.
num: Starting torque || Ροπή εκκίνησης || very low || πολύ μικρή
rel: capacitor-start, induction-motor

## capacitor-start | Split-phase and capacitor-start motor | Κινητήρας βοηθητικής φάσης και πυκνωτή εκκίνησης
lesson: L32
words: capacitor start; split phase; split-phase motor
photo: Condensatormotor 35W.jpg ; PieterJanR ; CC0 ; A capacitor motor || Κινητήρας με πυκνωτή
diagram: l32/capacitor-start.png
wiki: Induction motor
what: A single-phase motor with a second winding that gets it started. || Μονοφασικός κινητήρας με δεύτερο τύλιγμα που τον ξεκινά.
how: One phase only pulses and cannot start a rotor. The second winding gets a shifted current, and together they make a rotating field. || Μία φάση μόνο πάλλεται και δεν ξεκινά ρότορα. Το δεύτερο τύλιγμα παίρνει ρεύμα με διαφορά φάσης, και μαζί φτιάχνουν στρεφόμενο πεδίο.
spot: A round capacitor on its housing, and often a click as it reaches speed. || Ένας στρογγυλός πυκνωτής στο κέλυφος, και συχνά ένα «κλικ» όταν πιάνει στροφές.
use: Compressors, pumps and machines that start under load. || Συμπιεστές, αντλίες και μηχανές που ξεκινούν με φορτίο.
care: If it hums but does not turn, suspect the capacitor or the centrifugal switch. || Αν βουίζει αλλά δεν γυρίζει, υποψιάσου τον πυκνωτή ή τον φυγοκεντρικό διακόπτη.
fun: Give a stuck single-phase motor a push either way and it keeps turning that way. Do not try it with your hand. || Αν σπρώξεις έναν κολλημένο μονοφασικό κινητήρα προς όποια φορά, συνεχίζει προς τα εκεί. Μην το δοκιμάσεις με το χέρι.
num: Usual power || Συνήθης ισχύς || ≤ 1 hp
rel: motor-capacitor, shaded-pole

## motor-capacitor | Motor start capacitor | Πυκνωτής εκκίνησης κινητήρα
lesson: L32
words: starting capacitor
photo: Motor-Start-Capacitor.jpg ; Elcap ; CC0
wiki: Motor capacitor
what: A special capacitor that works on AC for a few seconds, only while a motor starts. || Ειδικός πυκνωτής που δουλεύει σε AC για λίγα δευτερόλεπτα, μόνο όσο ξεκινά ένας κινητήρας.
how: It shifts the current of the starting winding, and then a centrifugal switch cuts it out. || Μετατοπίζει το ρεύμα του τυλίγματος εκκίνησης, και μετά ένας φυγοκεντρικός διακόπτης τον βγάζει.
spot: A black cylinder with two terminals on top. || Μαύρος κύλινδρος με δύο ακροδέκτες πάνω.
use: Capacitor-start motors. || Κινητήρες με πυκνωτή εκκίνησης.
care: If the switch sticks, the capacitor stays on, overheats and can burst. Discharge it before touching. || Αν κολλήσει ο διακόπτης, ο πυκνωτής μένει μέσα, υπερθερμαίνεται και μπορεί να σκάσει. Εκφόρτισέ τον πριν τον αγγίξεις.
fun: It is a special electrolytic with no + and −, which is why it can take AC for a short time. || Είναι ειδικός ηλεκτρολυτικός χωρίς + και −, γι' αυτό αντέχει το AC για λίγο.
num: Works for || Δουλεύει για || a few seconds || λίγα δευτερόλεπτα
rel: capacitor-start, electrolytic-cap

## synchronous-motor | Synchronous motor | Σύγχρονος κινητήρας
lesson: L32
words: synchronous motor; σύγχρον* κινητήρ*
photo: Single phase low power synchronous clock motor with removed cover.jpg ; Temdor ; CC BY-SA 4.0 ; A small clock motor, opened || Μικρός κινητήρας ρολογιού, ανοιγμένος
diagram: l32/synchronous.png
wiki: Synchronous motor
what: A motor that turns at exactly the speed set by the frequency. || Κινητήρας που γυρίζει ακριβώς με τις στροφές που ορίζει η συχνότητα.
how: The rotor is itself a magnet and locks onto the rotating field. There is no slip. || Ο ρότορας είναι ο ίδιος μαγνήτης και κλειδώνει πάνω στο στρεφόμενο πεδίο. Δεν υπάρχει ολίσθηση.
spot: Slip rings for the rotor DC, or a permanent-magnet rotor in small ones. || Δακτυλίδια για το DC του ρότορα, ή ρότορας μόνιμου μαγνήτη στους μικρούς.
use: Flux gate compasses, propeller synchronisers, clocks. || Πυξίδες flux gate, συγχρονιστές ελίκων, ρολόγια.
care: Large ones do not start by themselves, and with too much load they fall out of step. || Οι μεγάλοι δεν ξεκινούν μόνοι τους, και με υπερβολικό φορτίο χάνουν τον συγχρονισμό.
fun: Plug-in electric clocks used the mains frequency as their pendulum. || Τα ηλεκτρικά ρολόγια πρίζας είχαν για εκκρεμές τη συχνότητα του δικτύου.
num: Slip || Ολίσθηση || 0
rel: induction-motor, alternator

## universal-motor | AC series (universal) motor | Κινητήρας universal (σειράς AC)
lesson: L32
words: universal motor; AC series motor
photo: Universalmotor 3.JPG ; Marrrci ; CC BY-SA 3.0
wiki: Universal motor
what: A series motor with brushes that runs on both AC and DC. || Κινητήρας σειράς με ψήκτρες που δουλεύει και σε AC και σε DC.
how: On AC, field and armature reverse together, so the torque keeps the same direction. || Στο AC το πεδίο και το τύμπανο αντιστρέφονται μαζί, οπότε η ροπή κρατά την ίδια φορά.
spot: Loud and fast, often with small sparks at the brushes. || Θορυβώδης και γρήγορος, συχνά με μικρούς σπινθήρες στις ψήκτρες.
use: Drills, grinders, saws, fans. || Δράπανα, τροχοί, πριόνια, ανεμιστήρες.
care: The brushes wear and make radio noise. Without load it runs very fast. || Οι ψήκτρες φθείρονται και κάνουν ραδιοθόρυβο. Χωρίς φορτίο γυρίζει πολύ γρήγορα.
fun: The sharp smell near a sparking drill is partly ozone (O₃) made by the sparks. || Η έντονη μυρωδιά δίπλα σε δράπανο που σπινθηρίζει είναι εν μέρει όζον (O₃) από τους σπινθήρες.
num: Runs on || Δουλεύει σε || AC + DC
rel: series-wound, brushes
