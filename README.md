# HC-PickleBall

Filipino anime-style 3D pickleball RPG: Campaign (100 stages), VS (1 vs 1 and 2 vs 2), Online VS, and the HC Mandaue Office Court.

Play: https://hc-pickleball-2026.web.app

- `docs/index.html` is the whole game (one file).
- Every push to `main` publishes it to Firebase Hosting through `.github/workflows/firebase-hosting.yml`
  (needs the `FIREBASE_SERVICE_ACCOUNT` repository secret).
- Online VS uses Firebase Authentication (email or Google) and the Realtime Database (`rooms/`).
