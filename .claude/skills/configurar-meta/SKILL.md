---
name: configurar-meta
description: A felhasználóval együtt létrehozza a saját Meta-alkalmazását, amely összeköti a WhatsAppot és az Instagramot ezzel a második aggyal, engedélyekkel, kulcsokkal és próbával. Csak akkor indul, ha beírják a /configurar-meta parancsot (Codexben: $configurar-meta). Ha beszélgetés közben szóba kerül a Meta, attól nem indul el.
disable-model-invocation: true
---

# A Meta-alkalmazásod

Ez egy saját belépő, a vállalkozás nevére, hogy az eszközei tudjanak beszélni a WhatsApppal és az Instagrammal. Egyszer kell elkészíteni, és mindkettőhöz jó. A létrehozása ingyenes.

**Így dolgozol:** üzenetenként egy lépés. Megmondod, melyik címre lépjen be, mi a gomb neve, és mit kell látnia, ha sikerült. Az oldal angol: minden gombot fordíts le neki. Ha a képernyőn mást lát, mondja el, mi áll ott, vagy küldjön képernyőképet, de úgy, hogy ne látsszon rajta kulcs.

Egyetlen dolgot kérdezz: „WhatsApphoz szeretnéd, Instagramhoz, vagy mindkettőhöz?”, és csak azt csináld meg, ami kell. A haladást a `contexto/mi-app-de-meta.md` fájlba írd: az alkalmazás neve, App ID, azonosítók és a kész lépések. A kulcsok nem oda kerülnek.

## 1. lépés · Fejlesztői fiók
1. https://developers.facebook.com > **Get Started** (Kezdés), vagy **My Apps** (Alkalmazásaim), ha már van ilyen, a szokásos Facebook-fiókjával.
2. Elfogadja a feltételeket, megerősíti a telefonszámát, és kiválaszt egy tetszőleges szerepkört.

## 2. lépés · A vállalkozás a Metánál
https://business.facebook.com > **Fiók létrehozása**: a vállalkozás neve, a saját neve és az e-mail-címe. Ha már hirdet, vagy kezel egy Facebook-oldalt, akkor valószínűleg már van ilyen fiókja: azt kell használni.

## 3. lépés · Az alkalmazás
1. https://developers.facebook.com/apps > **Create app** (Alkalmazás létrehozása). Név („[vállalkozás] asszisztense”) és e-mail-cím.
2. Mire használja (**Use cases**, felhasználási módok): **Connect with customers through WhatsApp** (kapcsolat az ügyfelekkel WhatsAppon), és ha Instagramot is szeretne, az Instagramos is (tartalom közzététele és üzenetek). Ha a második szürke, később hozzáadható itt: **Use cases > Add use case**. Ha egyáltalán nem szerepel, akkor egy második alkalmazás kell az **Other > Business** (Egyéb > Üzleti) lehetőséggel, és ott kell hozzáadni az **Instagram** terméket.
3. Kiválasztja a vállalkozását (2. lépés) > **Create app**.
4. Írd fel az **App ID**-t a `contexto/mi-app-de-meta.md` fájlba.

## 4. lépés · Közzététel
Ahhoz, hogy az ügyfelei üzeneteit megkapja, az alkalmazásnak közzétettnek kell lennie. A Meta kér egy oldalt az adatvédelmi tájékoztatóval, a felhasználási feltételekkel, és egy ikont.
1. Készítsd el a `trabajos/landing/privacidad.html` oldalt a `landing/privacidad.html` alapján, a vállalkozás adatlapjának adataival (GDPR szerint). Mutasd meg neki, és tedd közzé ugyanúgy, mint az értékesítési oldalát (`landing/publicar.md`).
2. **App settings > Basic** (Alkalmazásbeállítások > Alapadatok): a **Privacy Policy URL** (adatvédelmi tájékoztató címe) és a **User data deletion** (felhasználói adatok törlése) mezőbe ez a cím kerül; a **Terms of Service URL** (felhasználási feltételek címe) ugyanez, `#terminos` végződéssel; **App icon** (ikon): egy 1024 × 1024-es négyzet a logójával; **Category** (kategória): a szakmájához illő. **Save changes** (Mentés).
3. Menü: **Publish > Go live** (Közzététel > Élesítés). Ha a Meta a vállalkozás ellenőrzését kéri, ugyanez a felület megmondja, milyen dokumentumokat kell feltölteni. Amíg ellenőrzik, a próbaszámmal minden kipróbálható.

## 5. lépés · WhatsApp
1. Az alkalmazásban: **WhatsApp > API Setup** (API-beállítás). A Meta létrehoz egy próbaszámot. Add hozzá a mobilszámát a **To** (Címzett) mezőhöz, és kattintson a **Send message** (Üzenet küldése) gombra: kap egy üzenetet.
2. A saját száma: **Add phone number** (Telefonszám hozzáadása). Olyan szám kell, amelyre SMS vagy hívás érkezhet, és nincs WhatsApp-alkalmazáshoz kötve. Megadja a vállalkozás nevét és a kapott kódot.
3. Írd fel a `contexto/mi-app-de-meta.md` fájlba a **Phone number ID**-t (a telefonszám azonosítója) és a **WhatsApp Business Account ID**-t (a WhatsApp üzleti fiók azonosítója; szerepelhet **Messaging account ID** néven is).
4. A bankkártya: https://business.facebook.com/latest/billing_hub > a WhatsApp-fiók > fizetési mód hozzáadása. Az aktuális díjak: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
5. Az állandó kulcs: https://business.facebook.com/settings > **Rendszerfelhasználók > Hozzáadás** (adminisztrátori szerepkör) > **Eszközök hozzárendelése**: az alkalmazása, a WhatsApp-fiókja, és ha külön szerepel, az üzenetküldő fiókja is, teljes hozzáféréssel > **Azonosító létrehozása** ezekkel az engedélyekkel: `business_management`, `whatsapp_business_messaging` és `whatsapp_business_management`, lejárat: **Soha**. Kimásolja, és egyenesen beilleszti az n8n-be (`/configurar-whatsapp`, 3d. lépés).
6. Futtasd ezt: `python whatsapp/revisar_conexion.py --abrir`. Egy külön ablakban aktiválja a számát (kér egy 6 számjegyű PIN-kódot), ellenőrzi, hogy minden össze van-e kötve, és pótolja, ami hiányzik.

## 6. lépés · Instagram
1. Az alkalmazásban: **Instagram > API setup with Instagram login** (API-beállítás Instagram-bejelentkezéssel). Az 1. részben szerepelniük kell a közzétételi engedélyeknek (`instagram_business_content_publish`).
2. **Add account** (Fiók hozzáadása): belép a szakmai Instagram-fiókjával, és jóváhagyja. A fióknak nyilvánosnak kell lennie.
3. **Generate token** (Kulcs létrehozása): ezzel a kulccsal folytatja a `/configurar-instagram` 3. lépését.

## 7. lépés · Instagram- és Messenger-üzenetek
Ezeket a **Meta Business Suite > Beérkező üzenetek > Automatizálások** részben lehet beállítani: válasz az első üzenetre és gyakori kérdések, a `whatsapp/mis-respuestas.md` szövegeivel. Hivatalos útmutató: https://www.facebook.com/business/help/318238182723007

## A végén
Mutasd meg három sorban, mi lett összekötve. Írd be a `- [x] /configurar-meta` sort a `contexto/mis-opciones.md` fájlba, és a `decisiones/registro.md` fájlba ezt: „[dátum] · Meta-alkalmazás létrehozva”.

Hivatalos útmutatók: https://developers.facebook.com/documentation/development/create-an-app · https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started · https://developers.facebook.com/documentation/instagram-platform/overview
