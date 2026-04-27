# Planet Plant Store Submission Prep

This document turns the current prototype into a store-submission checklist tied to the codebase as it exists on April 26, 2026.

## Current app facts

- App name: `Planet Plant`
- App id / bundle id: `com.lorabailey.planetplant`
- Web bundle source: [/Users/lorabailey/my-app/src](/Users/lorabailey/my-app/src)
- iOS app display name: `Planet Plant`
- Android application id: `com.lorabailey.planetplant`
- Current app version:
  - iOS marketing version: `1.0`
  - Android version name: `1.0`
  - Android version code: `1`

## What is already prepared

- In-app privacy link:
  - [privacy.html](/Users/lorabailey/my-app/src/privacy.html)
- In-app support link:
  - [support.html](/Users/lorabailey/my-app/src/support.html)
- In-app links to both pages from the Growth Panel:
  - [index.html](/Users/lorabailey/my-app/src/index.html)
- Mobile app name and ids:
  - [capacitor.config.json](/Users/lorabailey/my-app/capacitor.config.json)
  - [Info.plist](/Users/lorabailey/my-app/ios/App/App/Info.plist)
  - [build.gradle](/Users/lorabailey/my-app/android/app/build.gradle)
- Branded icon source assets:
  - [/Users/lorabailey/my-app/resources/mobile](/Users/lorabailey/my-app/resources/mobile)

## Still manual before release

- Current support email in app pages: `planetplant.app@gmail.com`
- Host `privacy.html` and `support.html` on a public website for the App Store / Play Console metadata URLs.
- Finish iOS signing in Xcode with your Apple Team.
- Create an Android upload keystore or connect Play App Signing.
- Capture final screenshots from real native builds.
- Fill in App Store Connect and Play Console listing metadata.

## Draft store metadata

### Apple App Store

- Name: `Planet Plant`
- Subtitle: `Grow a quiet world in real time`
- Promotional text:
  - `Grow a seed into a tree in real time, shape your world, and watch the sky change with the clock.`
- Keywords:
  - `plant,growth,calm,nature,sky,tree,garden,relax,ambient,habit`
- Primary category suggestion:
  - `Lifestyle`
- Secondary category suggestion:
  - `Entertainment`

### Google Play

- App name: `Planet Plant`
- Short description:
  - `Grow a living plant world in real time.`
- Full description draft:
  - `Planet Plant is a calm real-time growth app where a small seed becomes a long-living tree as days pass in the real world.

Customize the background, plant family, and planter base, then watch your little world shift with the clock. Day turns to night, weather changes across the sky, and your plant evolves over time from seed to sprout to a mature living tree.

Planet Plant is designed as a gentle, local-first experience. In the current build there are no accounts, no ads, and no cloud sync. Your progress stays on your device, so you can return to the same world whenever you like.

Features:
- Real-time plant growth based on the day you start
- Live sky and clock-driven day and night changes
- Multiple plant families and world themes
- Planter base customization
- Long-term plant evolution beyond the early tree stage
- Calm visual atmosphere built for short daily check-ins`
- Category suggestion:
  - `Lifestyle`

## Reviewer notes draft

Use this as a starting point for App Store Connect review notes and Play testing notes:

`Planet Plant does not require login or account creation. The core flow is available immediately on launch. Tap Start Growth to begin, then use the Growth Panel to view plant day, stage, and clock. The app stores plant progress and selected customizations locally on device using local storage only. The current build has no ads, no third-party analytics, and no in-app purchases yet. Privacy Policy and Support links are available directly from the Growth Panel.`

## Privacy summary based on current code

This is an engineering summary, not a legal opinion.

Current code indicates:

- The app stores local progress and preferences only.
- No app account system exists.
- No analytics SDKs are present in the current code.
- No ad SDKs are present in the current code.
- No direct network fetch logic is present in the current app scene code.

Relevant files reviewed:

- [index.html](/Users/lorabailey/my-app/src/index.html)
- [index.js](/Users/lorabailey/my-app/src/index.js)
- [preload.js](/Users/lorabailey/my-app/src/preload.js)

If you later add analytics, ads, push notifications, cloud sync, accounts, or payments, both the privacy policy and store disclosures must be updated before submission.

## Screenshot plan

Recommended first set of native store screenshots:

1. Start screen with `Planet Plant` and `Start Growth`
2. Day scene with clear weather and compact Growth Panel
3. Night scene with moon, stars, and weather card
4. Customization state showing plant family and planter choices
5. Mature tree state showing long-term growth

App Store note:

- Apple allows you to upload the highest required iPhone screenshot size if the UI is the same across sizes, and those images can scale down.

Play note:

- Capture phone screenshots from the native Android build once the Android shell is tested.

## Signing setup

### iOS

- Open the iOS project in Xcode:
  - `npm run cap:open:ios`
- Select the `App` target.
- Under `Signing & Capabilities`, choose your Apple Team.
- Keep the bundle identifier:
  - `com.lorabailey.planetplant`
- For release, archive through Xcode and validate before upload.

### Android

- Open the Android project:
  - `npm run cap:open:android`
- Create or connect a release keystore.
- Decide whether to use Google-generated Play App Signing keys or your own upload key.
- Build an Android App Bundle (`.aab`) for Play submission.

## Real-device test checklist

- Launch from a fresh install
- Tap `Start Growth`
- Background and resume the app
- Force-quit and reopen
- Confirm progress is still present
- Test `Reset Growth`
- Test airplane mode / no network
- Confirm privacy and support pages open from inside the app
- Confirm layout on a real phone, not only the simulator
