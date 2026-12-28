# fil | Filters | Φίλτρα
words: filter; φίλτρ*
Circuits of capacitors and inductors that let some frequencies through and stop others. || Κυκλώματα από πυκνωτές και πηνία που αφήνουν κάποιες συχνότητες και κόβουν άλλες.

## capacitor-filter | Capacitor filter | Φίλτρο πυκνωτή
lesson: L23
words: capacitor filter; capacitor-input
diagram: l23/cap-filter.png
diagram: l23/cap-waves.png ; Rectifier output (dotted) and the smoothed voltage || Έξοδος ανορθωτή (διακεκομμένη) και η εξομαλυμένη τάση
wiki: Capacitor-input filter
what: One capacitor across the load that smooths the bumpy output of a rectifier. || Ένας πυκνωτής παράλληλα στο φορτίο που εξομαλύνει την κυματιστή έξοδο ενός ανορθωτή.
how: It charges at the peaks and feeds the load in the gaps between them. || Φορτίζεται στις κορυφές και τροφοδοτεί το φορτίο στα κενά ανάμεσά τους.
spot: A big electrolytic right after the rectifier. || Ένας μεγάλος ηλεκτρολυτικός αμέσως μετά τον ανορθωτή.
use: Most simple power supplies. || Στα περισσότερα απλά τροφοδοτικά.
care: The heavier the load, the more ripple is left. || Όσο μεγαλύτερο το φορτίο, τόσο περισσότερη κυμάτωση μένει.
fun: That is why the light of some chargers stays on for a moment after you unplug them. || Γι' αυτό το λαμπάκι σε κάποιους φορτιστές μένει λίγο αναμμένο αφού τους βγάλεις από την πρίζα.
num: Connection || Σύνδεση || parallel to the load || παράλληλα στο φορτίο
rel: electrolytic-cap, lc-filter, rectifier

## lc-filter | LC filter sections (L, T, π) | Φίλτρα LC (L, T, π)
lesson: L23
words: LC filter; LC filters; π filter; T-filter
diagram: l23/lc-sections.png
wiki: Electronic filter
elwiki: Ηλεκτρονικό φίλτρο
what: Coils and capacitors together: smoother than either alone. || Πηνία και πυκνωτές μαζί: καλύτερη εξομάλυνση από το καθένα μόνο του.
how: The coils in series hold the ripple back, and the capacitors in parallel lead it to ground. || Τα πηνία σε σειρά κρατούν την κυμάτωση, και οι πυκνωτές παράλληλα τη στέλνουν στη γείωση.
spot: Named after their shape in the diagram: L, T or π. || Παίρνουν το όνομά τους από το σχήμα στο διάγραμμα: L, T ή π.
use: Power supplies that need clean DC. || Τροφοδοτικά που θέλουν καθαρό DC.
care: Observe the polarity of the electrolytics. || Πρόσεξε την πολικότητα των ηλεκτρολυτικών.
fun: Each stage cleans what the previous one left, like a second rinse. || Κάθε βαθμίδα καθαρίζει ό,τι άφησε η προηγούμενη, σαν δεύτερο ξέβγαλμα.
num: Coils || Πηνία || in series || σε σειρά
num: Capacitors || Πυκνωτές || in parallel || παράλληλα
rel: choke, capacitor-filter

## low-pass | Low-pass filter | Χαμηλοπερατό φίλτρο
lesson: L23
words: low-pass filter; low-pass; χαμηλοπερατ*; βαθυπερατ*
diagram: l23/low-pass.png
photo: Hilofilter.agr.jpg ; Arnold Reinhold ; CC BY 2.5 ; A real filter that separates low and high frequencies || Πραγματικό φίλτρο που χωρίζει χαμηλές και υψηλές συχνότητες
wiki: Low-pass filter
what: Lets low frequencies through and cuts the high ones. || Αφήνει τις χαμηλές συχνότητες και κόβει τις υψηλές.
how: The series coil blocks high frequencies, and the parallel capacitor shorts out what is left of them. || Το πηνίο σε σειρά κόβει τις υψηλές, και ο παράλληλος πυκνωτής βραχυκυκλώνει ό,τι μένει από αυτές.
spot: Coil in series, capacitor across. || Πηνίο σε σειρά, πυκνωτής παράλληλα.
use: Removing radio noise from supply lines, feeding a bass speaker. || Αφαίρεση ραδιοθορύβου από γραμμές τροφοδοσίας, τροφοδοσία ηχείου μπάσων.
care: The cut is gradual, not a wall at the cut-off frequency. || Η αποκοπή είναι σταδιακή, όχι τοίχος στη συχνότητα αποκοπής.
fun: The party next door sounds like "boom boom" because the wall is a low-pass filter for sound. || Το πάρτι του γείτονα ακούγεται «μπουμ μπουμ» γιατί ο τοίχος είναι χαμηλοπερατό φίλτρο για τον ήχο.
num: Passes || Αφήνει || f < cut-off || f < αποκοπή
rel: high-pass, band-pass

## high-pass | High-pass filter | Υψιπερατό φίλτρο
lesson: L23
words: high-pass filter; high-pass; υψιπερατ*
diagram: l23/high-pass.png
wiki: High-pass filter
what: Lets high frequencies through and cuts the low ones, DC included. || Αφήνει τις υψηλές συχνότητες και κόβει τις χαμηλές, μαζί και το DC.
how: The series capacitor blocks low frequencies, and the parallel coil shorts out what is left of them. || Ο πυκνωτής σε σειρά κόβει τις χαμηλές, και το παράλληλο πηνίο βραχυκυκλώνει ό,τι μένει από αυτές.
spot: Capacitor in series, coil across: the low-pass with the parts swapped. || Πυκνωτής σε σειρά, πηνίο παράλληλα: το χαμηλοπερατό με τα εξαρτήματα ανάποδα.
use: Removing hum and rumble, feeding a tweeter. || Αφαίρεση βόμβου, τροφοδοσία ηχείου υψηλών (tweeter).
care: It is also called low-cut. Same thing, other name. || Λέγεται και low-cut. Ίδιο πράγμα, άλλο όνομα.
fun: The "low cut" switch on a microphone is there to reduce wind and footsteps. || Ο διακόπτης «low cut» στα μικρόφωνα υπάρχει για να μειώνει αέρα και βήματα.
num: Passes || Αφήνει || f > cut-off || f > αποκοπή
rel: low-pass, band-stop

## band-pass | Band-pass filter | Ζωνοπερατό φίλτρο
lesson: L23
words: band-pass filter; band-pass; ζωνοπερατ*
diagram: l23/band-pass.png
wiki: Band-pass filter
what: Lets one band of frequencies through and stops everything below and above it. || Αφήνει μία ζώνη συχνοτήτων και κόβει ό,τι είναι κάτω και πάνω από αυτήν.
how: A coil and a capacitor resonate at the wanted frequency, and only there is the path easy. || Ένα πηνίο και ένας πυκνωτής συντονίζονται στη συχνότητα που θέλουμε, και μόνο εκεί ο δρόμος είναι εύκολος.
spot: L and C in series in the line, or in parallel across it. || L και C σε σειρά μέσα στη γραμμή, ή παράλληλα σε αυτήν.
use: Radio receivers: choosing one station. || Δέκτες ραδιοφώνου: επιλογή ενός σταθμού.
care: Too narrow a band also cuts part of the signal you want. || Πολύ στενή ζώνη κόβει και μέρος του σήματος που θέλεις.
fun: When you tune an old radio you are moving a band-pass filter. || Όταν αλλάζεις σταθμό σε ένα παλιό ραδιόφωνο, μετακινείς ένα ζωνοπερατό φίλτρο.
num: Passes || Αφήνει || one band || μία ζώνη
rel: band-stop, variable-cap

## band-stop | Band-stop (notch) filter | Ζωνοφρακτικό φίλτρο (notch)
lesson: L23
words: band-stop filter; band-stop; notch filter; notch; band-reject; ζωνοφρακτικ*
diagram: l23/band-stop.png
wiki: Band-stop filter
what: Stops one band of frequencies and lets all the others through. || Κόβει μία ζώνη συχνοτήτων και αφήνει όλες τις άλλες.
how: At resonance the coil and capacitor block the line, or short the signal to ground. || Στον συντονισμό το πηνίο και ο πυκνωτής φράζουν τη γραμμή ή βραχυκυκλώνουν το σήμα στη γείωση.
spot: The opposite arrangement from the band-pass. || Η αντίθετη διάταξη από το ζωνοπερατό.
use: Removing one annoying tone, such as feedback in a PA system. || Αφαίρεση ενός ενοχλητικού τόνου, όπως το σφύριγμα του μικροφωνισμού.
care: A notch filter is the same thing with a very narrow band. || Το φίλτρο notch είναι το ίδιο με πολύ στενή ζώνη.
fun: During the 2010 World Cup some broadcasters used filters like this against the drone of the vuvuzelas. || Στο Μουντιάλ του 2010 κάποια κανάλια χρησιμοποίησαν τέτοια φίλτρα για τον βόμβο από τις βουβουζέλες.
num: Stops || Κόβει || one band || μία ζώνη
rel: band-pass
