<p align="center">
  <img src="docs/guide/hero.svg" alt="PSUT MyBus: a phone cycling through the Welcome, Sign up, Bus Schedule and QR Code screens" width="840">
</p>

# 🚌 How to build PSUT MyBus — the animated guide

Seven short steps, from an empty Flutter project to the finished four-screen app.
Every step has a **moving diagram**, the **real code** from this repository, and a **quick check** you can open to test yourself.

> **How to use this page**
> - ▶ Click any grey **summary line** to open the code or the answer.
> - ☑ Tick the checkboxes as you go (on GitHub, edit the file, or just keep track in your head).
> - 🎞 The diagrams are animated SVGs. They play on GitHub, in VS Code's Markdown preview, and in any browser.
> - Want every detail? The long version is [PSUT_MyBus_Interactive_Assignment_Guide.md](PSUT_MyBus_Interactive_Assignment_Guide.md).

---

## 🗺️ The map: four screens, five taps

<p align="center"><img src="docs/guide/flow.svg" alt="App flow: Welcome to Sign up or Bus Schedule, Sign up to Bus Schedule, Bus Schedule to QR Code and back" width="880"></p>

| From | Tap | Goes to | Code |
| --- | --- | --- | --- |
| Welcome | **Login** | Bus Schedule | `Navigator.pushNamed(context, AppRoutes.busSchedule)` |
| Welcome | **Create new account** | Sign up | `Navigator.pushNamed(context, AppRoutes.signup)` |
| Sign up | **Agree & Continue** | Bus Schedule | `Navigator.pushNamed(context, AppRoutes.busSchedule)` |
| Bus Schedule | **QR code** tab | QR Code | `Navigator.pushNamed(context, AppRoutes.qrCode)` |
| QR Code | **Bus schedule** tab or ← | Bus Schedule | `Navigator.pop(context)` |

Chat and Settings are only icons in the bottom bar. No login, database or real QR scanning is needed.

---

## Step 0 · Set up the project ⏱ 10 min

```bash
flutter create psut_mybus
cd psut_mybus
mkdir -p lib/core lib/routes lib/screens assets/images
flutter pub add google_fonts
```

Copy `logo.png`, `profile.png` and `QR.png` into `assets/images/`, then tell Flutter about them in `pubspec.yaml`:

```yaml
flutter:
  uses-material-design: true
  assets:
    - assets/images/
```

Run `flutter pub get`, start an emulator or simulator, then `flutter run`.

<details>
<summary>🧩 <b>Quick check:</b> the logo shows a red error box. What's wrong?</summary>

Usually one of three things:
1. The `assets:` lines are missing or badly indented in `pubspec.yaml` (YAML cares about spaces).
2. The file name doesn't match exactly. `QR.png` and `qr.png` are different files on many systems.
3. You didn't do a full restart after changing `pubspec.yaml`. Stop the app and run it again; hot reload is not enough.
</details>

- [ ] `flutter run` shows the default counter app
- [ ] Three images are in `assets/images/`

---

## Step 1 · Lay out the folders ⏱ 5 min

```text
lib/
├── main.dart                  ← starts the app
├── routes/app_route.dart      ← every page name in one place
├── core/                      ← pieces used on more than one page
│   ├── bottom_nav_bar.dart
│   └── bus_schedule_card.dart
└── screens/                   ← one file per page
    ├── landing_page.dart
    ├── signup_page.dart
    ├── bus_schedule_page.dart
    └── qr_code_page.dart
```

**Rule of thumb:** if two pages need it, it goes in `core/`. If only one page needs it, it stays in that page's file.

---

## Step 2 · `main.dart` and named routes ⏱ 15 min

<p align="center"><img src="docs/guide/route-stack.svg" alt="Route stack animation: Welcome, then Bus Schedule pushed, then QR Code pushed, then QR Code popped" width="840"></p>

Flutter keeps your pages in a **stack**. `pushNamed` puts a page on top; `pop` takes the top one off. The page you see is always the top card.

<details>
<summary>📄 <b>lib/main.dart</b></summary>

```dart
import 'package:flutter/material.dart';
import 'routes/app_route.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'PSUT MyBus',
      debugShowCheckedModeBanner: false,
      initialRoute: AppRoutes.landing,
      theme: ThemeData(colorSchemeSeed: Colors.blueAccent, scaffoldBackgroundColor: Colors.white),
      routes: AppRoutes.routes,
    );
  }
}
```
</details>

<details>
<summary>📄 <b>lib/routes/app_route.dart</b></summary>

```dart
import 'package:flutter/material.dart';

import '../screens/landing_page.dart';
import '../screens/signup_page.dart';
import '../screens/bus_schedule_page.dart';
import '../screens/qr_code_page.dart';

class AppRoutes {
  static const String landing = '/';
  static const String signup = '/signup';
  static const String busSchedule = '/bus-schedule';
  static const String qrCode = '/qr-code';

  static final Map<String, WidgetBuilder> routes = {
    landing: (context) => const LandingPage(),
    signup: (context) => SignUpPage(),
    busSchedule: (context) => BusSchedulePage(),
    qrCode: (context) => QRCodePage(),
  };
}
```
</details>

> 💡 **Tip:** build four empty pages first (each just `Scaffold(body: Center(child: Text('Sign up')))`), get the navigation working, *then* fill them in.

<details>
<summary>🧩 <b>Quick check:</b> why write <code>AppRoutes.qrCode</code> and not just <code>'/qr-code'</code>?</summary>

If you type the string by hand in five places, one typo (`'/qrCode'`) breaks navigation and nothing warns you. With a constant, a typo is a compile error, and you only change the path in one place.
</details>

- [ ] The app opens on the Welcome placeholder
- [ ] All four routes are in the map

---

## Step 3 · Welcome page ⏱ 20 min

<p align="center"><img src="docs/guide/widget-tree.svg" alt="The LandingPage widget tree appearing node by node, with the matching part of the screen appearing at the same time" width="840"></p>

Read the tree from top to bottom: every box on the left draws one part of the phone on the right. `Column` stacks its children vertically; `crossAxisAlignment: CrossAxisAlignment.stretch` makes the buttons full-width.

<details>
<summary>📄 <b>lib/screens/landing_page.dart</b> (shortened: one button shown)</summary>

```dart
class LandingPage extends StatelessWidget {
  const LandingPage({super.key});

  @override
  Widget build(context) {
    return Scaffold(
      appBar: AppBar(backgroundColor: Color(0xFF09248C)),
      body: SafeArea(
        child: Center(
          child: Padding(
            padding: const EdgeInsets.all(20),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                SizedBox(height: 20),
                Image.asset('assets/images/logo.png', height: 180, fit: BoxFit.contain),
                SizedBox(height: 20),
                Text(
                  'PSUT MyBus',
                  textAlign: TextAlign.center,
                  style: GoogleFonts.robotoSlab(fontSize: 36, fontWeight: FontWeight.bold, color: Colors.black),
                ),
                SizedBox(height: 20),
                ElevatedButton(
                  style: ElevatedButton.styleFrom(
                    backgroundColor: Color(0xFF09248C),
                    elevation: 10,
                    minimumSize: const Size(double.infinity, 55),
                  ),
                  onPressed: () {
                    Navigator.pushNamed(context, AppRoutes.busSchedule);
                  },
                  child: Text('Login', style: GoogleFonts.robotoSlab(fontSize: 26, color: Colors.white)),
                ),
                // ...SizedBox(height: 20) + OutlinedButton('Create new account') → AppRoutes.signup
              ],
            ),
          ),
        ),
      ),
    );
  }
}
```
</details>

<details>
<summary>🧩 <b>Quick check:</b> why is this a <code>StatelessWidget</code>?</summary>

Nothing on the Welcome page changes while you look at it. The buttons only move you to another page; they don't change anything *on this* page. No changing data means no state.
</details>

- [ ] Logo, title and two navy buttons show
- [ ] **Login** opens Bus Schedule, **Create new account** opens Sign up

---

## Step 4 · Sign-up page and the password eye ⏱ 30 min

<p align="center"><img src="docs/guide/password-toggle.svg" alt="Tapping the eye icon flips _hidePassword between true and false, and the field switches between dots and the real password" width="840"></p>

This is the only page that **changes after it appears**, so it is a `StatefulWidget`. Each password field has its own `bool`. Tapping the eye calls `setState`, which flips the bool, and Flutter runs `build()` again with the new value.

<details>
<summary>📄 <b>The state and one password field</b> from <code>signup_page.dart</code></summary>

```dart
class SignUpPage extends StatefulWidget {
  const SignUpPage({super.key});

  @override
  State<SignUpPage> createState() => _SignUpPageState();
}

class _SignUpPageState extends State<SignUpPage> {
  bool _hidePassword = true;
  bool _hideConfirm = true;

  // inside build(), in the form's Column:
  TextField(
    obscureText: _hidePassword,
    decoration: InputDecoration(
      hintText: 'Password',
      border: OutlineInputBorder(),
      suffixIcon: IconButton(
        onPressed: () {
          setState(() {
            _hidePassword = !_hidePassword;
          });
        },
        icon: Icon(
          _hidePassword ? Icons.visibility : Icons.visibility_off,
          color: Colors.grey,
        ),
      ),
    ),
  ),
```

The **Re-confirm Password** field is the same, using `_hideConfirm`. The two faded logos in the corners are `Image.asset`s inside a `Stack`, placed with `Positioned(top: 75, left: -80)` and `Positioned(bottom: -10, right: -90)`.
</details>

<details>
<summary>🧩 <b>Quick check:</b> what happens if you change the bool <i>without</i> <code>setState</code>?</summary>

The variable changes, but Flutter isn't told to redraw, so the screen stays the same until something else triggers a rebuild. `setState` is the "please redraw me" signal.
</details>

<details>
<summary>🧩 <b>Quick check:</b> why two bools instead of one?</summary>

With one bool, tapping either eye would reveal **both** fields. Two bools let each field toggle on its own.
</details>

- [ ] Name, Student ID, Email, Password and Re-confirm fields show
- [ ] Each eye toggles only its own field
- [ ] **Agree & Continue** opens Bus Schedule

---

## Step 5 · The reusable bus card ⏱ 20 min

<p align="center"><img src="docs/guide/card-anatomy.svg" alt="Each constructor value of BusScheduleCard is highlighted together with the part of the card it fills" width="840"></p>

Write the card **once**, then use it five times with different values. The card only knows how to *look*; the page decides *what* it shows.

<details>
<summary>📄 <b>lib/core/bus_schedule_card.dart</b> (layout skeleton)</summary>

```dart
class BusScheduleCard extends StatelessWidget {
  final String _date;
  final String _arrivalTime;
  final String _busNumber;
  final String _departure;
  final String _destination;

  const BusScheduleCard({super.key, required this._date, required this._arrivalTime,
      required this._busNumber, required this._departure, required this._destination});

  @override
  Widget build(context) {
    return Container(
      margin: EdgeInsets.only(bottom: 8),
      padding: EdgeInsets.all(15),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(15),
        border: Border.all(color: Colors.blueGrey.shade500),
      ),
      child: Column(children: [
        Row(mainAxisAlignment: MainAxisAlignment.spaceAround, children: [
          Text(_date, style: const TextStyle(color: Colors.grey, fontSize: 12)),
          Text('Arriving $_arrivalTime', style: const TextStyle(color: Colors.grey, fontSize: 12)),
        ]),
        SizedBox(height: 15),
        Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Icon(Icons.directions_bus, color: Color(0xFF081B70), size: 20),
          SizedBox(width: 10),
          Container(                         // the cyan bus-number badge
            width: 55,
            decoration: BoxDecoration(color: Color(0xFF00ACD6), borderRadius: BorderRadius.circular(10)),
            alignment: Alignment.center,
            child: Text(_busNumber),
          ),
          SizedBox(width: 10),
          Expanded(child: Text(_departure, style: const TextStyle(color: Colors.grey, fontSize: 13))),
          const Text('······→', style: TextStyle(color: Colors.grey)),
          const SizedBox(width: 8),
          Expanded(child: Text(_destination, style: const TextStyle(color: Colors.grey, fontSize: 13))),
        ]),
      ]),
    );
  }
}
```

The fields start with `_` (private), yet callers still write `date:` and `busNumber:`. That is Dart's **private named parameters** feature, which is why `pubspec.yaml` asks for Dart `^3.13.5`. On an older SDK, name the fields `date`, `busNumber`… without the underscore.
</details>

<details>
<summary>🧩 <b>Quick check:</b> why are the two place names wrapped in <code>Expanded</code>?</summary>

"Princess Sumaya University for Technology" is long. Without `Expanded`, the `Row` tries to fit it on one line and you get the yellow-and-black **overflow** stripes. `Expanded` gives each name a share of the leftover width and lets the text wrap.
</details>

- [ ] One card looks like the design
- [ ] Long names wrap instead of overflowing

---

## Step 6 · Bus Schedule page and the bottom bar ⏱ 25 min

The page is a `Scaffold` with three parts:

| Part | Widget | Notes |
| --- | --- | --- |
| Top | `AppBar` | round ← button (`Navigator.pop`), title `Column`: "Bus Schedule" + navy "Madinah Line" |
| Middle | `ListView` | five `BusScheduleCard(...)`s, `padding: EdgeInsets.all(12)` |
| Bottom | `BottomNavBar(currentIndex: 1)` | shared with the QR page |

<details>
<summary>📄 <b>lib/core/bottom_nav_bar.dart</b>: the part that moves between pages</summary>

```dart
class BottomNavBar extends StatelessWidget {
  final int currentIndex;
  const BottomNavBar({super.key, required this.currentIndex});

  @override
  Widget build(context) {
    return BottomNavigationBar(
      currentIndex: currentIndex,
      type: BottomNavigationBarType.fixed,   // needed for 4+ items
      onTap: (index) {
        if (index == currentIndex) return;   // already here
        if (index == 1) {
          Navigator.pop(context);            // QR → back to Bus Schedule
        } else if (index == 2) {
          Navigator.pushNamed(context, AppRoutes.qrCode);
        }
      },
      items: [
        BottomNavigationBarItem(icon: Icon(Icons.forum), label: 'Chat'),
        BottomNavigationBarItem(icon: Icon(Icons.menu_book), label: 'Bus schedule'),
        BottomNavigationBarItem(
          icon: Stack(alignment: Alignment.center, children: [
            Icon(Icons.crop_free, size: 30),
            Icon(Icons.view_week, size: 20),
          ]),
          label: 'QR code',
        ),
        BottomNavigationBarItem(icon: Icon(Icons.settings), label: 'Settings'),
      ],
    );
  }
}
```
</details>

<details>
<summary>🧩 <b>Quick check:</b> why <code>pop</code> for the Bus tab instead of <code>pushNamed</code>?</summary>

You only reach the QR page *from* Bus Schedule, so Bus Schedule is already right underneath it on the stack. `pop` goes back to it. `pushNamed` would put a **second** Bus Schedule on top, and the back button would then take you to the wrong place.
</details>

- [ ] Five cards scroll
- [ ] The QR code tab opens the QR page

---

## Step 7 · QR Code page ⏱ 10 min

A `Center` → `Column` with a title and two images, plus the same bottom bar with `currentIndex: 2`:

<details>
<summary>📄 <b>The body of <code>qr_code_page.dart</code></b></summary>

```dart
body: Center(
  child: Column(children: [
    SizedBox(height: 15),
    Text('QR Code', style: GoogleFonts.robotoSlab(fontSize: 22, fontWeight: FontWeight.bold, color: Colors.black)),
    const SizedBox(height: 20),
    Image.asset('assets/images/profile.png', height: 125, width: 125),
    const SizedBox(height: 20),
    Image.asset('assets/images/QR.png', height: 230, width: 230),
  ]),
),
bottomNavigationBar: const BottomNavBar(currentIndex: 2),
```
</details>

- [ ] Profile picture and QR image show
- [ ] The Bus schedule tab and the ← button both return to Bus Schedule

---

## 🏁 Final check

```bash
flutter analyze
flutter run
```

Click through the whole map at the top of this page: every arrow should work, and pressing back should never land you on a duplicate page.

<details>
<summary>🔧 <b>Common errors and fixes</b></summary>

| You see | Likely cause | Fix |
| --- | --- | --- |
| `Could not find a generator for route` | The route name isn't in the map | Use the `AppRoutes.` constant; check the map entry |
| Yellow-black stripes on a card | Text too wide for a `Row` | Wrap the text in `Expanded` |
| `Unable to load asset` | Missing `assets:` entry or wrong file name | Fix `pubspec.yaml`, then do a full restart |
| Eye icon does nothing | Bool changed without `setState` | Put the change inside `setState(() { ... })` |
| Only 3 bottom tabs look right | Default `shifting` type | `type: BottomNavigationBarType.fixed` |
</details>

<details>
<summary>🚀 <b>Stretch goals</b> (not required)</summary>

- Move the five schedule entries into a `List` and build the cards with `ListView.builder`.
- Check that the two passwords match before **Agree & Continue** lets you through.
- Add simple Chat and Settings pages so every tab goes somewhere.
- Replace the default counter test in `test/widget_test.dart` with one that taps **Login** and expects "Madinah Line".
</details>

---

<sub>The diagrams in <code>docs/guide/</code> are hand-built animated SVGs (CSS only, no scripts), so GitHub can show them safely.</sub>
