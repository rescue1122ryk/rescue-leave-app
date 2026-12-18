# Rescue 1122 Leave App - Setup (Roman Urdu)

## Hissa 1: Server (aap ka hosting cmsryk.free.je)
1. `server/api.php` aur `server/admin.html` ko hosting ke `htdocs` mein upload karen.
2. `api.php` kholen aur upar do passwords badlen:
   - `$APP_KEY`   (yeh app ki key hai)
   - `$ADMIN_KEY` (yeh PC par admin page ka password hai)
3. Employees ka data (optional): `server/employees.sample.json` ko apne asli data se badlen,
   phir hosting par `data/employees.json` ke naam se upload karen (pehli request ke baad `data` folder khud ban jata hai,
   ya khud bana len).
4. PC par browser mein kholen: `https://cmsryk.free.je/admin.html` (isko bookmark kar len).

## Hissa 2: APK GitHub se banana
1. `www/config.js` mein `APP_KEY` wohi likhen jo `api.php` mein hai. `SERVER` apne hosting ka address rakhen.
2. GitHub par naya repository banayen (e.g. `rescue-leave-app`).
3. Is poore folder ki files upload karen. **`.github` folder zaroor upload hona chahiye** (us mein APK banane ka workflow hai).
4. Repository ke **Actions** tab mein "Build APK" chalega (5-8 minute). Na chale to "Run workflow" dabayen.
5. Kaam khatam hone par us run mein neeche **Artifacts** mein `rescue-leave-apk` download karen. Zip kholen, andar `app-debug.apk` hai.
6. APK ko mobile par bhej kar install karen ("Unknown sources" ki ijazat dena pare gi).

## Istemal
- App pehli baar khulti hai to profile (code, naam, father, designation, place, status, contact) ek baar save karen.
- Phir sirf form chunen, date / din / wajah / time likhen aur "PC par bhejen" dabayen.
- PC par admin page par request aaye gi (awaz ke sath) jis par naam, leave type, date, wajah nazar aaye gi.
  **Approve** ya **Reject** dabayen. Approve ke baad **Print** dabayen (ya "Approve par khud print" tick karen).
- Mobile app mein "Meri requests" mein Approved / Rejected nazar aata hai.

## Zaroori
- PC ka browser (admin page) khula hona chahiye, aur printer wala PC on ho.
- Print ke waqt chahen to Chrome mein "Default printer" set kar den, aur Chrome ko `--kiosk-printing` ke sath chala len
  to print bina dialog ke seedha nikle ga.
