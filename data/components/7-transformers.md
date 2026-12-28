# tra | Transformers | Μετασχηματιστές
words: transformer; μετασχηματιστ*
Two coils that share a magnetic field. They change AC voltage with no moving parts, and they do not work on steady DC. || Δύο πηνία που μοιράζονται ένα μαγνητικό πεδίο. Αλλάζουν την τάση του AC χωρίς κινούμενα μέρη, και δεν δουλεύουν σε σταθερό DC.

## power-transformer | Power transformer | Μετασχηματιστής ισχύος
lesson: L29, L30
words: power transformer; voltage transformer; iron-core transformer
photo: Philips N4422 without background.png ; Raimond Spekking ; CC BY-SA 4.0
diagram: l29/core-windings.png
wiki: Transformer
elwiki: Μετασχηματιστής
what: Raises or lowers an AC voltage for a power supply. || Ανεβάζει ή κατεβάζει την τάση AC για ένα τροφοδοτικό.
how: The primary makes a changing flux in the iron core, and the flux induces a voltage in the secondary in proportion to its turns. || Το πρωτεύον φτιάχνει μεταβαλλόμενη ροή στον πυρήνα, και αυτή επάγει στο δευτερεύον τάση ανάλογη με τις σπείρες του.
spot: Heavy, with two or more coils on a core of thin steel sheets. || Βαρύς, με δύο ή περισσότερα πηνία σε πυρήνα από λεπτά φύλλα χάλυβα.
use: Feeding rectifiers and equipment that needs a different voltage from the bus. || Τροφοδοσία ανορθωτών και συσκευών που θέλουν άλλη τάση από τον ζυγό.
care: Connected to DC it has no back EMF, so it draws a very large current and can burn out. || Αν συνδεθεί σε DC δεν έχει αντι-ΗΕΔ, οπότε τραβά πολύ μεγάλο ρεύμα και μπορεί να καεί.
fun: The hum is the core itself: magnetism stretches the steel a little, twice in every cycle. || Ο βόμβος είναι ο ίδιος ο πυρήνας: ο μαγνητισμός τεντώνει λίγο τον χάλυβα, δύο φορές σε κάθε κύκλο.
num: Voltage ratio || Λόγος τάσεων || = turns ratio || = λόγος σπειρών
num: Efficiency || Απόδοση || ≈ 97 %
rel: autotransformer, three-phase-transformer, inductor

## audio-transformer | Audio transformer | Μετασχηματιστής ακουστικών συχνοτήτων
lesson: L29
words: audio transformer
photo: Line level audio transformers.jpg ; Binksternet ; CC BY-SA 3.0
wiki: Transformer types
what: A small transformer for sound signals. || Μικρός μετασχηματιστής για ηχητικά σήματα.
how: Same principle as the power type, but built to treat all audible frequencies as equally as possible. || Ίδια αρχή με τον μετασχηματιστή ισχύος, αλλά φτιαγμένος να φέρεται όσο γίνεται ίδια σε όλες τις ακουστές συχνότητες.
spot: Like a tiny power transformer, often in a metal shield. || Σαν μικροσκοπικός μετασχηματιστής ισχύος, συχνά μέσα σε μεταλλική θωράκιση.
use: Audio equipment: connecting circuits without joining their grounds. || Εξοπλισμός ήχου: σύνδεση κυκλωμάτων χωρίς να ενώνονται οι γειώσεις τους.
care: DC through it can saturate the core and distort the sound. || DC από μέσα του μπορεί να κορέσει τον πυρήνα και να παραμορφώσει τον ήχο.
fun: Musicians use one in a "DI box" to get rid of hum on stage. || Οι μουσικοί τον έχουν στο «DI box» για να γλιτώνουν τον βόμβο στη σκηνή.
num: Range || Περιοχή || 20 Hz – 20 kHz
rel: power-transformer, rf-transformer

## rf-transformer | RF transformer | Μετασχηματιστής ραδιοσυχνοτήτων (RF)
lesson: L29
words: RF transformer
photo: IF transformer.JPG ; Chetvorno ; CC0 ; From a radio, with its metal can removed || Από ραδιόφωνο, χωρίς το μεταλλικό του κουτί
wiki: Transformer types
what: A transformer for radio frequencies, with an air core in the notes. || Μετασχηματιστής για ραδιοσυχνότητες, με πυρήνα αέρα στις σημειώσεις.
how: At such high frequencies ordinary iron would lose too much energy, so the coils are coupled through air (or ferrite). || Σε τόσο υψηλές συχνότητες ο κοινός σίδηρος θα έχανε πολλή ενέργεια, οπότε τα πηνία συνδέονται μέσω αέρα (ή φερρίτη).
spot: Thin wire on a small tube, often inside a small metal can. || Λεπτό σύρμα σε μικρό σωληνάκι, συχνά μέσα σε μικρό μεταλλικό κουτί.
use: Radio receivers and transmitters. || Δέκτες και πομποί ραδιοφώνου.
care: The core screw, if there is one, is a precise setting. Do not turn it without instruments. || Η βίδα του πυρήνα, αν υπάρχει, είναι ρύθμιση ακριβείας. Μην τη γυρίζεις χωρίς όργανα.
fun: Wireless phone charging works the same way: one coil in the pad, the other in the phone. || Η ασύρματη φόρτιση κινητού δουλεύει με τον ίδιο τρόπο: ένα πηνίο στη βάση, το άλλο στο κινητό.
num: Core || Πυρήνας || air || αέρας
rel: audio-transformer, variable-cap

## autotransformer | Autotransformer | Αυτομετασχηματιστής
lesson: L30, L29
words: autotransformer; αυτομετασχηματιστ*
photo: Variable autotransformer 0-220 V, 4 A, 880 VA-1095.jpg ; Raimond Spekking ; CC BY-SA 4.0 ; A variable autotransformer (variac) || Μεταβλητός αυτομετασχηματιστής (variac)
diagram: l30/autotransformer.png
wiki: Autotransformer
what: A transformer with only one winding: part of it serves both input and output. || Μετασχηματιστής με ένα μόνο τύλιγμα: ένα μέρος του δουλεύει και για είσοδο και για έξοδο.
how: A tap takes off part of the turns, and so part of the voltage. || Μια λήψη παίρνει μέρος των σπειρών, άρα και μέρος της τάσης.
spot: Often three terminals instead of four. The variable type has a knob on top of a ring coil. || Συχνά τρεις ακροδέκτες αντί για τέσσερις. Ο μεταβλητός έχει κουμπί πάνω σε δακτυλιοειδές πηνίο.
use: Running 110–120 V equipment on 220–240 V, and the reverse. || Λειτουργία συσκευών 110–120 V σε 220–240 V, και το αντίστροφο.
care: There is no isolation: the output is electrically connected to the supply. || Δεν υπάρχει απομόνωση: η έξοδος είναι ηλεκτρικά ενωμένη με την τροφοδοσία.
fun: "Auto" does not mean automatic. It is the Greek αυτός: the single winding does the job by itself. || Το «αυτο-» δεν σημαίνει αυτόματος: το ένα τύλιγμα κάνει μόνο του τη δουλειά.
num: Windings || Τυλίγματα || 1
num: Tap in the middle || Λήψη στη μέση || 50 % V
rel: power-transformer

## current-transformer | Current transformer (CT) | Μετασχηματιστής ρεύματος (CT)
lesson: L29
words: current transformer; μετασχηματιστ* ρεύματος; CT
photo: Stromwandler-f-50A.JPG ; emeko ; Public domain
diagram: l29/vt-ct.png
wiki: Current transformer
what: A ring around a power cable that measures its current without cutting it. || Ένας δακτύλιος γύρω από καλώδιο ισχύος που μετρά το ρεύμα του χωρίς να το κόψει.
how: The cable itself is the primary. The coil on the ring gives a small current in proportion. || Το ίδιο το καλώδιο είναι το πρωτεύον. Το πηνίο του δακτυλίου δίνει ένα μικρό ανάλογο ρεύμα.
spot: A block with a hole through it. The aircraft type is marked H1 and H2. || Κομμάτι με τρύπα στη μέση. Ο τύπος αεροσκάφους έχει σήμανση H1 και H2.
use: Generator protection and load measurement. || Προστασία γεννήτριας και μέτρηση φορτίου.
care: Never leave the secondary open while current flows: a dangerously high voltage appears. H1 faces the generator. || Μην αφήνεις ποτέ ανοιχτό το δευτερεύον όσο περνά ρεύμα: εμφανίζεται επικίνδυνα υψηλή τάση. Το H1 βλέπει τη γεννήτρια.
fun: The jaws of an AC clamp meter are a current transformer that opens. || Η δαγκάνα της αμπεροτσιμπίδας AC είναι μετασχηματιστής ρεύματος που ανοίγει.
num: Primary || Πρωτεύον || the cable itself || το ίδιο το καλώδιο
rel: clamp-meter, toroid

## three-phase-transformer | Three-phase transformer | Τριφασικός μετασχηματιστής
lesson: L30
words: three-phase transformer; τριφασικ* μετασχηματιστ*
photo: Leistungstrafo Wicklungen.jpg ; Faruku ; Public domain ; Windings of a large power transformer || Τυλίγματα μεγάλου μετασχηματιστή ισχύος
diagram: l30/star-delta.png
wiki: Three-phase electric power
elwiki: Τριφασικό σύστημα
what: Three transformers in one, for three-phase power. || Τρεις μετασχηματιστές σε έναν, για τριφασική ισχύ.
how: Each phase has its own primary and secondary. They are connected in star (Y) or delta (Δ). || Κάθε φάση έχει δικό της πρωτεύον και δευτερεύον. Συνδέονται σε αστέρα (Y) ή τρίγωνο (Δ).
spot: Three columns of windings side by side. || Τρεις στήλες τυλιγμάτων δίπλα δίπλα.
use: Large power: networks, airports, transformer-rectifier units. || Μεγάλη ισχύς: δίκτυα, αεροδρόμια, μονάδες μετασχηματιστή-ανορθωτή.
care: The √3 goes to the voltage in star and to the current in delta. || Το √3 πάει στην τάση στον αστέρα και στο ρεύμα στο τρίγωνο.
fun: The one that feeds your neighbourhood gives 400 V between phases, which is 230 V to neutral: 400 / 1.73 ≈ 230. || Αυτός που τροφοδοτεί τη γειτονιά σου δίνει 400 V μεταξύ φάσεων, δηλαδή 230 V προς τον ουδέτερο: 400 / 1,73 ≈ 230.
num: Star, line voltage || Αστέρας, πολική τάση || 1.73 × V phase || 1.73 × V φάσης
num: Delta, line current || Τρίγωνο, ρεύμα γραμμής || 1.73 × I phase || 1.73 × I φάσης
rel: power-transformer, alternator
