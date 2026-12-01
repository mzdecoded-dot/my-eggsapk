# Egg Ledger (APK project)
by Muhammad Mudassar

## APK banane ke steps (GitHub par)
1. github.com par naya repository banayen (Private rakh sakte hain).
2. Is zip ko extract karein. Andar ke **sab files aur folders** repository mein upload karein
   (Add file > Upload files). `.github` folder zaroor upload hona chahiye.
   Agar `.github` upload na ho (hidden folder), to Add file > Create new file mein naam likhein
   `.github/workflows/build-apk.yml` aur `workflow/build-apk.yml` ka matn paste karein.
3. Upload ke baad **Actions** tab kholein. "Build Egg Ledger APK" khud chalega
   (ya Run workflow dabayen). 5-8 minute lagte hain.
4. Green tick ke baad us run par jayen, neeche **Artifacts** mein `Egg-Ledger-APK` download karein.
5. Zip kholein, `app-debug.apk` phone mein install karein (Unknown sources allow karein).

## Daily notification (raat 9:15 pm)
- App kholein, upar **bell** dabayen, Notifications ko Allow karein.
- Phone Settings > Apps > Egg Ledger > Battery > **Unrestricted** karein.
- Android 12+: "Alarms & reminders" ki ijazat dein.

## Data
Records phone mein save hote hain. App uninstall karne par data chala jata hai.

## Files
- `www/index.html` : poori app
- `capacitor.config.json` : app ka naam (Egg Ledger) aur id
- `resources/android-res` : egg logo aur notification icon
