---
name: configurar-meta
description: Δημιουργεί μαζί με τον χρήστη τη δική του εφαρμογή της Meta, αυτή που ενώνει το WhatsApp και το Instagram με αυτόν τον Δεύτερο Εγκέφαλο, με άδειες, κλειδιά και δοκιμή. Χρησιμοποιείται μόνο όταν γράφουν την εντολή /configurar-meta (στο Codex, $configurar-meta). Η αναφορά της Meta σε μια συζήτηση δεν την ενεργοποιεί.
disable-model-invocation: true
---

# Η εφαρμογή σας της Meta

Είναι ένα δικό τους πάσο, στο όνομα της επιχείρησής τους, για να μιλούν τα εργαλεία τους με το WhatsApp και με το Instagram. Φτιάχνεται μία φορά και κάνει και για τα δύο. Η δημιουργία της είναι δωρεάν.

**Πώς δουλεύεις:** ένα βήμα ανά μήνυμα. Τους λες σε ποια διεύθυνση να μπουν, το όνομα του κουμπιού και τι πρέπει να δουν όταν πήγε καλά. Εξήγησέ τους κάθε κουμπί με απλά λόγια, ένα ένα. Αν η οθόνη δείχνει κάτι διαφορετικό, ας σου πουν τι λέει ή ας σου στείλουν ένα στιγμιότυπο χωρίς κλειδιά σε κοινή θέα.

Ρώτα ένα μόνο πράγμα: «Τη θέλετε για το WhatsApp, για το Instagram ή και για τα δύο;» και κάνε μόνο ό,τι αναλογεί. Η πρόοδος, στο `contexto/mi-app-de-meta.md`: όνομα της εφαρμογής, App ID, αναγνωριστικά και βήματα που έγιναν. Τα κλειδιά δεν μπαίνουν εκεί.

## Βήμα 1 · Ο λογαριασμός προγραμματιστή τους
1. https://developers.facebook.com > **Get Started** (ή **My Apps**, αν έχουν ήδη), με το Facebook που χρησιμοποιούν πάντα.
2. Δέχονται τους όρους, επιβεβαιώνουν το τηλέφωνό τους και διαλέγουν έναν οποιονδήποτε ρόλο.

## Βήμα 2 · Η επιχείρησή τους στη Meta
https://business.facebook.com > **Δημιουργία λογαριασμού**: όνομα της επιχείρησης, το όνομά τους και το email τους. Αν κάνουν ήδη διαφημίσεις ή διαχειρίζονται μια σελίδα, μάλλον υπάρχει ήδη: χρησιμοποιείται αυτός.

## Βήμα 3 · Η εφαρμογή
1. https://developers.facebook.com/apps > **Create app**. Όνομα («Βοηθός [επιχείρηση]») και email.
2. Σε τι χρησιμεύει (**Use cases**): **Connect with customers through WhatsApp** και, αν θέλουν Instagram, αυτό του Instagram (δημοσίευση περιεχομένου και μηνύματα). Αν το δεύτερο εμφανίζεται γκρι, προστίθεται μετά από το **Use cases > Add use case**· κι αν δεν υπάρχει, φτιάχνεται δεύτερη εφαρμογή με **Other > Business** και εκεί προστίθεται το προϊόν **Instagram**.
3. Διαλέγουν την επιχείρησή τους (Βήμα 2) > **Create app**.
4. Σημείωσε το **App ID** στο `contexto/mi-app-de-meta.md`.

## Βήμα 4 · Δημοσίευση
Για να λαμβάνει μηνύματα από τους πελάτες τους, η εφαρμογή πρέπει να είναι δημοσιευμένη. Η Meta ζητά μια σελίδα με την πολιτική απορρήτου τους, τους όρους τους και ένα εικονίδιο.
1. Φτιάξε το `trabajos/landing/privacidad.html` από το `landing/privacidad.html` και τα στοιχεία της καρτέλας. Δείξε τους τη σελίδα και δημοσίευσέ τη όπως τη σελίδα πωλήσεών τους (`landing/publicar.md`).
2. **App settings > Basic:** **Privacy Policy URL** και **User data deletion** με αυτή τη διεύθυνση· **Terms of Service URL**, η ίδια με `#terminos` στο τέλος· **App icon**, ένα τετράγωνο 1024 × 1024 με το λογότυπό τους· **Category**, αυτή του κλάδου τους. **Save changes**.
3. Μενού **Publish > Go live**. Αν η Meta ζητήσει επαλήθευση της επιχείρησης, το ίδιο το πάνελ λέει ποια έγγραφα να προστεθούν· όσο τα ελέγχει, όλα μπορούν να δοκιμάζονται με τον δοκιμαστικό αριθμό.

## Βήμα 5 · WhatsApp
1. Στην εφαρμογή: **WhatsApp > API Setup**. Η Meta δημιουργεί έναν δοκιμαστικό αριθμό. Προσθέτουν το κινητό τους στο **To** και πατούν **Send message**: τους έρχεται ένα μήνυμα.
2. Ο αριθμός τους: **Add phone number**, με έναν που δέχεται SMS ή κλήσεις και δεν είναι σε εφαρμογή WhatsApp. Όνομα της επιχείρησης και ο κωδικός που τους έρχεται.
3. Σημείωσε στο `contexto/mi-app-de-meta.md` το **Phone number ID** και το **WhatsApp Business Account ID** (μπορεί να εμφανίζεται ως **Messaging account ID**).
4. Η κάρτα πληρωμής: https://business.facebook.com/latest/billing_hub > ο λογαριασμός WhatsApp > προσθήκη τρόπου πληρωμής. Τρέχουσες τιμές: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
5. Το μόνιμο κλειδί: https://business.facebook.com/settings > **Χρήστες συστήματος > Προσθήκη** (ρόλος διαχειριστή) > **Ανάθεση στοιχείων**: η εφαρμογή τους, ο λογαριασμός τους WhatsApp και, αν εμφανίζεται χωριστά, ο λογαριασμός μηνυμάτων τους, με πλήρη έλεγχο > **Δημιουργία token** με τις άδειες `business_management`, `whatsapp_business_messaging` και `whatsapp_business_management`, και λήξη **Ποτέ**. Το αντιγράφουν και το επικολλούν κατευθείαν στο n8n (`/configurar-whatsapp`, βήμα 3d).
6. Τρέξε `python whatsapp/revisar_conexion.py --abrir`: σε ξεχωριστό παράθυρο ενεργοποιεί τον αριθμό τους (τους ζητά να διαλέξουν ένα PIN 6 ψηφίων), ελέγχει ότι όλα είναι ενωμένα και συμπληρώνει ό,τι λείπει.

## Βήμα 6 · Instagram
1. Στην εφαρμογή: **Instagram > API setup with Instagram login**. Στο μέρος 1 πρέπει να υπάρχουν οι άδειες δημοσίευσης περιεχομένου (`instagram_business_content_publish`).
2. **Add account**: συνδέονται με το επαγγελματικό τους Instagram και δέχονται. Ο λογαριασμός πρέπει να είναι δημόσιος.
3. **Generate token**: με αυτό το κλειδί συνεχίζει το `/configurar-instagram`, βήμα 3.

## Βήμα 7 · Μηνύματα Instagram και Messenger
Ρυθμίζονται στο **Meta Business Suite > Εισερχόμενα > Αυτοματισμοί**: απάντηση στο πρώτο μήνυμα και συχνές ερωτήσεις, με τα κείμενα από το `whatsapp/mis-respuestas.md`. Επίσημος οδηγός: https://www.facebook.com/business/help/318238182723007

## Στο τέλος
Δείξε τι έμεινε ενωμένο, σε τρεις γραμμές. Πρόσθεσε `- [x] /configurar-meta` στο `contexto/mis-opciones.md` και σημείωσε στο `decisiones/registro.md`: «[ημερομηνία] · Δημιουργήθηκε η εφαρμογή της Meta».

Επίσημοι οδηγοί: https://developers.facebook.com/documentation/development/create-an-app · https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started · https://developers.facebook.com/documentation/instagram-platform/overview
