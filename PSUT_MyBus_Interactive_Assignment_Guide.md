# PSUT MyBus — Interactive Flutter Assignment Guide

**Mobile Application Development • Assignment 2 • Fall 2026/2027**

King Hussein Faculty of Computing Sciences | Department of Computer Science | Princess Sumaya University for Technology

This guide teaches you to build the PSUT MyBus application yourself, one feature at a time. Use the supplied assignment mockups as the visual specification. Try each task first, then open the expandable hints or worked examples if you get stuck. The aim is to understand the implementation, not simply copy a completed repository.

**Reference project:** [yousefammmar/mobile-assignment](https://github.com/yousefammmar/mobile-assignment) (main branch, reviewed 19 December 2026).

> **How to use this interactive guide:** Open it in GitHub or a Markdown viewer that supports GitHub-flavored Markdown. Click the expandable sections to reveal hints and examples; follow the table of contents links. The checkboxes are a progress worksheet: edit the Markdown to mark completed tasks if your viewer does not support editing. Mermaid diagrams and collapsible sections may not render in every Markdown viewer. No external scripts or app are required.

## Contents

1. [Assignment requirements](#1-assignment-requirements)
2. [Project setup and running the repository](#2-project-setup-and-running-the-repository)
3. [Folder structure and architecture](#3-folder-structure-and-architecture)
4. [Essential Flutter and Dart concepts](#4-essential-flutter-and-dart-concepts)
5. [Entry point and named routes](#5-entry-point-and-named-routes)
6. [Welcome page](#6-welcome-page)
7. [Sign-up page](#7-sign-up-page)
8. [Reusable bottom navigation](#8-reusable-bottom-navigation)
9. [Reusable bus schedule card](#9-reusable-bus-schedule-card)
10. [Bus Schedule page and data](#10-bus-schedule-page-and-data)
11. [QR Code page](#11-qr-code-page)
12. [Design reference and widgets](#12-design-reference-and-widgets)
13. [Debugging and common errors](#13-debugging-and-common-errors)
14. [Testing and final verification](#14-testing-and-final-verification)
15. [Self-assessment and next steps](#15-self-assessment-and-next-steps)

---

## 1. Assignment requirements

The original assignment is worth **8 marks**. Build four mobile screens and reproduce the provided designs as closely as possible. No mark-by-mark breakdown is specified here.

| Screen | Required content | Required behavior |
| --- | --- | --- |
| Welcome | PSUT MyBus logo, app name, Login, New Account | Login opens Bus Schedule; New Account opens Sign Up. |
| Sign Up | Name, student ID, university email, password, re-confirm password, notes, Agree & Continue | Password visibility icons must work. The reference app also opens Bus Schedule when the button is pressed. |
| Bus Schedule | Madinah Line title, date/time, arrival time, bus number, departure and destination for each entry | Display bottom navigation; tapping QR Code opens QR Code. |
| QR Code | Student profile picture and QR code | Display the same bottom navigation; allow returning to Bus Schedule. |

The bottom navigation includes **Chat, Bus Schedule, QR Code and Settings**. Chat and Settings are visual placeholders in this assignment; separate screens are not requested.

### App flow

```mermaid
flowchart TD
    A["Welcome"] -->|New Account| B["Sign Up"]
    A -->|Login| C["Bus Schedule"]
    B -->|Agree & Continue| C
    C -->|QR Code tab| D["QR Code"]
    D -->|Bus Schedule tab or Back| C
    B -->|Back| A
```

Plain-text equivalent: Welcome → Sign Up or Bus Schedule; Sign Up → Bus Schedule; Bus Schedule ↔ QR Code.

### Scope: what you do not need to build

- Real account registration, account database, or authentication.
- Live bus tracking or live schedule API.
- Generating, scanning, or validating a secure QR ticket.
- Chat or Settings screens.
- Firebase or another cloud service.

The repository is a UI and navigation assignment. The profile and QR images are static assets, and Login/Agree & Continue simply navigate.

**Progress**

- [ ] Understand all four screens.
- [ ] Identify the required navigation paths.
- [ ] Compare the assignment's design images with the finished app.

[Back to contents](#contents)

---

## 2. Project setup and running the repository

### Option A — inspect and run the reference repository

Install Flutter and verify that the Flutter-bundled Dart SDK satisfies the repository's environment constraint.

```bash
flutter --version
flutter doctor
git clone https://github.com/yousefammmar/mobile-assignment.git
cd mobile-assignment
flutter pub get
flutter devices
flutter run
```

On a Mac, start an iOS Simulator or an Android Emulator before running. If multiple devices are listed, select one in your IDE or run `flutter run -d DEVICE_ID` using the ID returned by `flutter devices`.

Run `flutter analyze` after each milestone. Run `flutter test` after creating a relevant test (see Section 14).

### Option B — build it from a blank Flutter project

```bash
flutter create psut_mybus
cd psut_mybus
mkdir -p lib/core lib/routes lib/screens assets/images
flutter pub add google_fonts
```

Open the project in VS Code or Android Studio. Remove the default counter UI from `lib/main.dart`. Create the Dart files shown in Section 3. Use the reference app only when you need help.

### Dependencies and image assets

The [current pubspec.yaml](https://github.com/yousefammmar/mobile-assignment/blob/main/pubspec.yaml) declares:

```yaml
environment:
  sdk: ^3.13.5

dependencies:
  flutter:
    sdk: flutter
  cupertino_icons: ^1.0.8
  google_fonts: ^9.0.0

flutter:
  uses-material-design: true
  assets:
    - assets/images/
```

This is an excerpt: when editing your generated `pubspec.yaml`, preserve its other required keys and dev dependencies. The declared SDK constraint means the reference requires Dart 3.13.5 or a compatible later 3.x release. For an independent build, use dependency versions compatible with your installed Flutter SDK rather than blindly changing version constraints.

Copy or download the three provided images into the exact folder:

| File | Used on |
| --- | --- |
| [logo.png](https://github.com/yousefammmar/mobile-assignment/blob/main/assets/images/logo.png) | Welcome and Sign Up |
| [profile.png](https://github.com/yousefammmar/mobile-assignment/blob/main/assets/images/profile.png) | QR Code |
| [QR.png](https://github.com/yousefammmar/mobile-assignment/blob/main/assets/images/QR.png) | QR Code |

Then run `flutter pub get` from the project root. File names and paths are case-sensitive on some platforms. In particular, use `QR.png`, not `qr.png`.

<details>
<summary><strong>Quick check: why do we need pubspec.yaml?</strong></summary>

Flutter uses it to declare dependencies, assets, SDK compatibility, and project metadata. If an image folder is missing from the assets declaration, `Image.asset()` may not be able to load its file. Adding a plugin also requires dependency resolution.

</details>

- [ ] Flutter SDK and target device are ready.
- [ ] `flutter pub get` succeeds.
- [ ] Three image files exist under `assets/images/`.
- [ ] App launches on the chosen device.

[Back to contents](#contents)

---

## 3. Folder structure and architecture

The current repository separates page code, shared components and route configuration. The shared files are **directly under lib/core/**; there is no additional widgets subfolder in the current source.

```text
mobile-assignment/
├── lib/
│   ├── main.dart
│   ├── routes/
│   │   └── app_route.dart
│   ├── core/
│   │   ├── bottom_nav_bar.dart
│   │   └── bus_schedule_card.dart
│   └── screens/
│       ├── landing_page.dart
│       ├── signup_page.dart
│       ├── bus_schedule_page.dart
│       └── qr_code_page.dart
├── assets/
│   └── images/
│       ├── logo.png
│       ├── profile.png
│       └── QR.png
├── test/
│   └── widget_test.dart
├── pubspec.yaml
├── analysis_options.yaml
├── README.md
└── platform folders (android, ios, web, etc.)
```

### What belongs where?

| File | Responsibility | Concept |
| --- | --- | --- |
| [main.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/main.dart) | Start the app and configure MaterialApp | Entry point, application theme |
| [app_route.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/routes/app_route.dart) | Define route names and widget builders | Named navigation |
| [landing_page.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/screens/landing_page.dart) | Logo, app name, two buttons | Static layout and navigation |
| [signup_page.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/screens/signup_page.dart) | Registration form UI and password toggles | State, TextField |
| [bus_schedule_page.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/screens/bus_schedule_page.dart) | Titles, list of five entries, navigation | ListView, composition |
| [qr_code_page.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/screens/qr_code_page.dart) | Static profile and QR image | Image assets |
| [bottom_nav_bar.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/core/bottom_nav_bar.dart) | Shared tabs and navigation logic | Reusability, currentIndex |
| [bus_schedule_card.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/core/bus_schedule_card.dart) | Single visual schedule entry | Widget constructor, layout |
| [widget_test.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/test/widget_test.dart) | Widget tests | Currently a generated counter test; needs updating |

<details>
<summary><strong>Why not put everything in main.dart?</strong></summary>

A large file makes code difficult to navigate, test and reuse. A shared widget in core can be inserted in different pages without duplicating its implementation. A schedule card should describe only how one record looks; the page supplies each record's data.

</details>

[Back to contents](#contents)

---

## 4. Essential Flutter and Dart concepts

### Widgets and the widget tree

Flutter builds an interface by nesting widgets. Each widget has a responsibility.

| Concept | Meaning in this project |
| --- | --- |
| `Scaffold` | Provides a page structure: appBar, body and bottomNavigationBar. |
| `StatelessWidget` | Represents UI with no mutable internal state, such as the static schedule card. |
| `StatefulWidget` | Represents UI that can change, such as hiding and revealing passwords. |
| `build(context)` | Returns the widget tree for the current configuration or state. |
| `setState(() { ... })` | Updates state and requests a rebuild. |
| `Container` | Adds dimensions, padding, decoration and alignment. |
| `Row` / `Column` | Arranges children horizontally / vertically. |
| `Expanded` | Allocates remaining space inside a bounded Row or Column. |
| `SizedBox` | Creates a fixed gap or constrains size. |
| `ListView` | Scrolls through content, useful for forms and schedule lists. |
| `SafeArea` | Keeps content away from system UI and screen cutouts. |
| `Stack` / `Positioned` | Layers and positions the sign-up background images. |

### Constructor example

A reusable card receives data through its constructor:

```dart
class ExampleCard extends StatelessWidget
{
  final String title;

  const ExampleCard({super.key, required this.title});

  @override
  Widget build(context)
  {
    return Text(title);
  }
}
```

Use it as `ExampleCard(title: 'First entry')` and `ExampleCard(title: 'Second entry')`.

- `final` means a field is assigned once for an instance.
- `required` means the caller must provide that argument.
- `const` allows compile-time constant construction when its arguments are constant.
- An underscore at the start of a field name makes it library-private in Dart.
- `super.key` passes the widget key to the parent constructor.

<details>
<summary><strong>Practice: which screens need StatefulWidget?</strong></summary>

Sign Up uses StatefulWidget because password visibility changes after interaction. Welcome, Bus Schedule and QR Code use StatelessWidget because the reference content is fixed. BottomNavBar receives its index from outside and uses named navigation, so it does not need to mutate its own state.

</details>

[Back to contents](#contents)

---

## 5. Entry point and named routes

**Goal:** connect the four pages without hardcoding different route strings throughout the UI.

Create basic placeholder page classes first, each returning a Scaffold with its name. Then wire them up. As you build each page, replace the placeholder with its real UI.

### Step 1 — main.dart

```dart
import 'package:flutter/material.dart';
import 'routes/app_route.dart';

void main()
{
  runApp(const MyApp());
}

class MyApp extends StatelessWidget
{
  const MyApp({super.key});

  @override
  Widget build(context)
  {
    return MaterialApp
    (
      title: 'PSUT MyBus',
      debugShowCheckedModeBanner: false,
      initialRoute: AppRoutes.landing,
      theme: ThemeData(
        colorSchemeSeed: Colors.blueAccent,
        scaffoldBackgroundColor: Colors.white,
      ),
      routes: AppRoutes.routes,
    );
  }
}
```

### Step 2 — app_route.dart

Use the exact reference class names. Dart is case-sensitive: the current QR class is `QRCodePage`.

<details>
<summary><strong>Reveal the routes map</strong></summary>

```dart
import 'package:flutter/material.dart';

import '../screens/landing_page.dart';
import '../screens/signup_page.dart';
import '../screens/bus_schedule_page.dart';
import '../screens/qr_code_page.dart';

class AppRoutes
{
  static const String landing = '/';
  static const String signup = '/signup';
  static const String busSchedule = '/bus-schedule';
  static const String qrCode = '/qr-code';

  static final Map<String, WidgetBuilder> routes =
  {
    landing: (context) => const LandingPage(),
    signup: (context) => const SignUpPage(),
    busSchedule: (context) => const BusSchedulePage(),
    qrCode: (context) => const QRCodePage(),
  };
}
```

This equivalent version uses const constructors for all four pages, which the current classes support.

</details>

### Step 3 — use the routes

Push a named page onto the route stack:

```dart
Navigator.pushNamed(context, AppRoutes.busSchedule);
```

Remove the current page and go back:

```dart
Navigator.pop(context);
```

**Route stack practice:** after tapping Login, the stack is Welcome → Bus Schedule. After tapping QR Code, it is Welcome → Bus Schedule → QR Code. Popping QR Code returns to Bus Schedule without adding a duplicate page.

<details>
<summary><strong>Challenge: why does /qrCode not work?</strong></summary>

The registered string is /qr-code, with a hyphen. The string must exactly match a key in the routes map. Use AppRoutes.qrCode instead of repeating the literal. Also ensure the route entry is not commented out.

</details>

- [ ] Initial route opens Welcome.
- [ ] All four routes are registered.
- [ ] Class names match the route builders.

[Back to contents](#contents)

---

## 6. Welcome page

**Source:** [landing_page.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/screens/landing_page.dart)

### Build the layout in this order

1. Define `LandingPage extends StatelessWidget` with a const constructor.
2. Return a white Scaffold and a blue AppBar.
3. Put the content inside SafeArea, Center and Padding(20).
4. Use a Column with mainAxisAlignment.center and crossAxisAlignment.stretch.
5. Add the logo image, title, two buttons and vertical gaps.
6. Connect the buttons to their named routes.

```text
Scaffold
├── AppBar
└── SafeArea
    └── Center
        └── Padding
            └── Column
                ├── Image.asset (logo)
                ├── Text (PSUT MyBus)
                ├── ElevatedButton (Login)
                └── OutlinedButton (Create new account)
```

### Values from the reference

| Element | Value |
| --- | --- |
| AppBar / button blue | 0xFF09248C |
| Main padding | 20 |
| Logo height | 180; BoxFit.contain |
| Title | Roboto Slab, 36, bold, black |
| Buttons | min height 55, width fills available space |
| Button label | Roboto Slab, 26, white |
| Gaps | 20 |

<details>
<summary><strong>Hint: how to build and configure the login button</strong></summary>

Import the route class and Google Fonts in the page.

```dart
ElevatedButton
(
  style: ElevatedButton.styleFrom
  (
    backgroundColor: Color(0xFF09248C),
    elevation: 10,
    minimumSize: const Size(double.infinity, 55),
  ),
  onPressed: ()
  {
    Navigator.pushNamed(context, AppRoutes.busSchedule);
  },
  child: Text
  (
    'Login',
    style: GoogleFonts.robotoSlab(
      fontSize: 26,
      color: Colors.white,
    ),
  ),
)
```

For the second button, use OutlinedButton.styleFrom with side: BorderSide.none and the same background color and dimensions. Change onPressed to push AppRoutes.signup. The assignment mockup says New Account; the current code uses Create new account.

</details>

**Try yourself:** change a SizedBox height by 10 and hot reload. Observe which gap changes; then restore the value.

- [ ] Correct logo and title.
- [ ] Login navigates to Bus Schedule.
- [ ] Create new account navigates to Sign Up.
- [ ] Buttons look like the supplied design.

[Back to contents](#contents)

---

## 7. Sign-up page

**Source:** [signup_page.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/screens/signup_page.dart)

This is the only screen in the reference that manages mutable UI state.

### Step 1 — create the StatefulWidget

```dart
class SignUpPage extends StatefulWidget
{
  const SignUpPage({super.key});

  @override
  State<SignUpPage> createState()
  {
    return _SignUpPageState();
  }
}

class _SignUpPageState extends State<SignUpPage>
{
  bool _hidePassword = true;
  bool _hideConfirm = true;

  @override
  Widget build(context)
  {
    // Replace this placeholder with the completed form.
    return Scaffold();
  }
}
```

The two variables are independent so that revealing the password does not also reveal the confirmation.

### Step 2 — build the background and scrollable form

```text
Scaffold (navy background)
└── SafeArea (bottom: false)
    └── Container (white)
        └── Stack
            ├── Positioned (logo, top left)
            ├── Positioned (logo, bottom right)
            ├── Container (white38 overlay)
            └── ListView (form)
                ├── Row → Back IconButton
                ├── Text: Sign up
                ├── TextField: Name
                ├── TextField: Student ID
                ├── Text: instruction
                ├── TextField: University Email
                ├── Text: notification note
                ├── TextField: Password
                ├── TextField: Re-confirm Password
                └── ElevatedButton: Agree & Continue
```

| Reference setting | Value |
| --- | --- |
| Background | 0xFF081B70 |
| First logo position | top 75, left -80, size 175 × 175 |
| Second logo position | bottom -10, right -90, size 175 × 175 |
| Overlay | Colors.white38 |
| ListView padding | horizontal 32, vertical 12 |
| Heading | Roboto Slab, bold, 31 |
| Field/hint font | Roboto Slab, 17 |
| Note | Roboto Slab, 14, black54 |
| Field border | OutlineInputBorder |
| Agree & Continue | background Color.fromRGBO(26, 35, 126, 0.8); label size 24 |

Use SizedBox for gaps: reference uses 65 after Back, 70 after the title, 10 between initial fields, 6 before notes, 14 before the next field, 12 between password fields, 48 before the button and 45 after it.

<details>
<summary><strong>Worked example: a normal text field and its instruction</strong></summary>

```dart
TextField
(
  style: fieldStyle,
  keyboardType: TextInputType.number,
  decoration: InputDecoration
  (
    hintText: 'Student ID Number:',
    hintStyle: hint,
    border: OutlineInputBorder(),
  ),
),
SizedBox(height: 6),
Text(
  'Make sure it matches the name on your student ID.',
  style: note,
),
```

Define `fieldStyle`, `hint`, and `note` in build using GoogleFonts.robotoSlab. For University Email set keyboardType: TextInputType.emailAddress and display the bus notification message. Name uses the default text keyboard.

</details>

### Step 3 — password visibility

<details>
<summary><strong>Reveal password field code</strong></summary>

```dart
TextField
(
  style: fieldStyle,
  obscureText: _hidePassword,
  decoration: InputDecoration
  (
    hintText: 'Password',
    hintStyle: hint,
    border: OutlineInputBorder(),
    suffixIcon: IconButton
    (
      onPressed: ()
      {
        setState(()
        {
          _hidePassword = !_hidePassword;
        });
      },
      icon: Icon
      (
        _hidePassword ? Icons.visibility : Icons.visibility_off,
        color: Colors.grey,
      ),
    ),
  ),
)
```

Copy the structure for re-confirm password, but change the hint and every state reference to `_hideConfirm`.

</details>

### Step 4 — continuation button

```dart
onPressed: ()
{
  Navigator.pushNamed(context, AppRoutes.busSchedule);
},
```

Use an ElevatedButton with padding 13 and zero elevation, with a white label reading Agree & Continue. To fade the navy background while retaining white text, use the reference color:

```dart
backgroundColor: Color.fromRGBO(26, 35, 126, 0.8),
```

Or, as an alternative on a supported Flutter SDK, use `Color(0xFF081B70).withValues(alpha: 0.7)`. This changes the background only, not the button's interaction.

<details>
<summary><strong>Check your understanding: what if I remove setState?</strong></summary>

Changing the boolean alone does not request a rebuild. The visual state might remain unchanged until another event causes a rebuild. setState makes Flutter rebuild the widget using the new value.

</details>

- [ ] Both decorative images and form display.
- [ ] All five inputs are present.
- [ ] Each password can be independently hidden/revealed.
- [ ] Form scrolls when the keyboard appears.
- [ ] Back and Agree & Continue routes behave correctly.

[Back to contents](#contents)

---

## 8. Reusable bottom navigation

**Source:** [bottom_nav_bar.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/core/bottom_nav_bar.dart)

Create this shared widget before finishing the Bus Schedule and QR Code pages. Both pages use it.

| Index | Label | Icon | Reference interaction |
| --- | --- | --- | --- |
| 0 | Chat | Icons.forum | Placeholder |
| 1 | Bus schedule | Icons.menu_book | Return to schedule from QR |
| 2 | QR code | Stacked crop_free and view_week | Push QR page |
| 3 | Settings | Icons.settings | Placeholder |

### Step 1 — constructor and appearance

```dart
class BottomNavBar extends StatelessWidget
{
  final int currentIndex;

  const BottomNavBar({super.key, required this.currentIndex});

  @override
  Widget build(context)
  {
    // Return the BottomNavigationBar here.
    return SizedBox();
  }
}
```

Create a BottomNavigationBar in build. Use BottomNavigationBarType.fixed, white background, navy selected/unselected colors, label size 11, and Roboto Slab label styles. Populate its items with the four icons and labels from the table.

### Step 2 — make the tabs work

<details>
<summary><strong>Reveal the onTap handler and route import</strong></summary>

In `lib/core/bottom_nav_bar.dart` import:

```dart
import '../routes/app_route.dart';
```

Inside BottomNavigationBar:

```dart
currentIndex: currentIndex,
onTap: (index)
{
  if (index == currentIndex) return;

  if (index == 1)
  {
    Navigator.pop(context);
  }
  else if (index == 2)
  {
    Navigator.pushNamed(context, AppRoutes.qrCode);
  }
},
```

Placeholders 0 and 3 intentionally do nothing. The pop-based return assumes the QR page is pushed from Bus Schedule, as in this app's required flow.

</details>

<details>
<summary><strong>Worked example: the reference QR icon</strong></summary>

```dart
BottomNavigationBarItem
(
  icon: Stack
  (
    alignment: Alignment.center,
    children:
    [
      Icon(Icons.crop_free, size: 30),
      Icon(Icons.view_week, size: 20),
    ],
  ),
  label: 'QR code',
),
```

Alternatively use the standard Icons.qr_code_scanner if it looks closer to your design. It is only a navigation icon; it is not a functional scanner.

</details>

### Step 3 — reuse on the two pages

Import `../core/bottom_nav_bar.dart` in each screen file. Add these as properties of each Scaffold:

```dart
// Bus Schedule page
bottomNavigationBar: const BottomNavBar(currentIndex: 1),

// QR Code page
bottomNavigationBar: const BottomNavBar(currentIndex: 2),
```

- [ ] All four icons and labels appear.
- [ ] Schedule opens QR; QR returns to schedule.
- [ ] Tapping current tab does not add a new route.
- [ ] No duplicate navigation widget implementation.

[Back to contents](#contents)

---

## 9. Reusable bus schedule card

**Source:** [bus_schedule_card.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/core/bus_schedule_card.dart)

Each entry has its own data, but the same visual structure. Write one component that receives data rather than creating five different classes.

### Step 1 — fields and constructor

```dart
class BusScheduleCard extends StatelessWidget
{
  final String _date;
  final String _arrivalTime;
  final String _busNumber;
  final String _departure;
  final String _destination;

  const BusScheduleCard
  (
    {
      super.key,
      required this._date,
      required this._arrivalTime,
      required this._busNumber,
      required this._departure,
      required this._destination,
    }
  );

  @override
  Widget build(context)
  {
    return Container();
  }
}
```

The reference uses private named initializing parameters (Dart 3.12+). Callers use the public names without underscores, e.g. `date: '14 Sept 2023, 8:00 AM'`.

<details>
<summary><strong>Alternative constructor for older Dart language versions</strong></summary>

Keep the private field declarations, but use a public named parameter and an initializer list for each.

```dart
const BusScheduleCard
(
  {
    super.key,
    required String date,
    required String arrivalTime,
    required String busNumber,
    required String departure,
    required String destination,
  }
) : _date = date,
    _arrivalTime = arrivalTime,
    _busNumber = busNumber,
    _departure = departure,
    _destination = destination;
```

This also keeps the caller's API unchanged. If a compiler complains about a Dart language feature, check the SDK and language version rather than merely changing the syntax at call sites.

</details>

### Step 2 — visual structure

```text
Container (border, corners, margin, padding)
└── Column
    ├── Row: date | Arriving time
    ├── SizedBox(height: 15)
    └── Row
        ├── Bus icon
        ├── SizedBox
        ├── Number Container
        ├── SizedBox
        ├── Expanded → departure
        ├── Text → dotted arrow
        ├── SizedBox
        └── Expanded → destination
```

| Reference measurement | Value |
| --- | --- |
| Bottom margin | 8 |
| Card padding | 15 |
| Border radius | 15 |
| Border color | Colors.blueGrey.shade500 |
| Top row font size | 12, grey |
| Gap between rows | 15 |
| Bus icon | Icons.directions_bus, size 20, navy |
| Number badge | width 55, radius 10, cyan 0xFF00ACD6 |
| Locations | grey, size 13, wrapped using Expanded |
| Arrow | Text('······→'), grey |

### Step 3 — build the interior

<details>
<summary><strong>Reveal a complete build method for the card</strong></summary>

Replace the placeholder build method only.

```dart
@override
Widget build(context)
{
  final topStyle = TextStyle(color: Colors.grey, fontSize: 12);
  final locationStyle = TextStyle(color: Colors.grey, fontSize: 13);

  return Container
  (
    margin: const EdgeInsets.only(bottom: 8),
    padding: const EdgeInsets.all(15),
    decoration: BoxDecoration
    (
      color: Colors.white,
      borderRadius: BorderRadius.circular(15),
      border: Border.all(color: Colors.blueGrey.shade500),
    ),
    child: Column
    (
      children:
      [
        Row
        (
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children:
          [
            Text(_date, style: topStyle),
            Text('Arriving $_arrivalTime', style: topStyle),
          ],
        ),
        const SizedBox(height: 15),
        Row
        (
          crossAxisAlignment: CrossAxisAlignment.start,
          children:
          [
            const Icon(
              Icons.directions_bus,
              color: Color(0xFF081B70),
              size: 20,
            ),
            const SizedBox(width: 10),
            Container
            (
              width: 55,
              decoration: BoxDecoration(
                color: Color(0xFF00ACD6),
                borderRadius: BorderRadius.circular(10),
              ),
              alignment: Alignment.center,
              child: Text(_busNumber),
            ),
            const SizedBox(width: 10),
            Expanded(child: Text(_departure, style: locationStyle)),
            const Text('······→', style: TextStyle(color: Colors.grey)),
            const SizedBox(width: 8),
            Expanded(child: Text(_destination, style: locationStyle)),
          ],
        ),
      ],
    ),
  );
}
```

This worked example is equivalent to the current reference card, with spaceBetween instead of spaceAround to align the top text to the sides.

</details>

### Why Expanded matters

Long locations can wrap onto multiple lines. Expanded allocates the remaining row width between the two text columns. Do **not** wrap the entire second Row in an outer Row without giving the inner Row a bounded width. That is the unbounded-width layout error explained in Section 13.

- [ ] Card uses all five constructor values.
- [ ] Location labels wrap without overflow.
- [ ] Badge and icon are visually aligned.
- [ ] Card can display a second record with no code changes to the widget.

[Back to contents](#contents)

---

## 10. Bus Schedule page and data

**Source:** [bus_schedule_page.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/screens/bus_schedule_page.dart)

### Step 1 — build the page around the card component

- Use a StatelessWidget with a const constructor.
- Add a white Scaffold and an AppBar with a circular navy Back button.
- Use toolbarHeight: 80, centerTitle: true, and a Column as the title.
- Put Bus Schedule in Roboto Slab, size 20, bold black.
- Put Madinah Line in Roboto Slab, size 24, bold navy.
- Use ListView with padding 12.
- Attach BottomNavBar(currentIndex: 1).
- Import the card using `../core/bus_schedule_card.dart` and the nav bar using `../core/bottom_nav_bar.dart`.

### Step 2 — the actual schedule data

The current repository stores the records directly in the page as five BusScheduleCard calls. All records use the same date string and bus number:

**Date/time:** 14 Sept 2023, 8:00 AM · **Bus number:** 3.

| Entry | Arrival | Departure | Destination |
| --- | --- | --- | --- |
| 1 | 7:00 AM | Princess Sumaya University for Technology | Al-Waha Circle |
| 2 | 7:05 AM | Al-Waha Circle | Harmeen Intersection |
| 3 | 7:10 AM | Nexus Mall Koramangala | 7th Circle |
| 4 | 7:15 AM | Nexus Mall Koramangala | 8th Circle |
| 5 | 7:18 AM | Nexus Mall Koramangala | At the Roundabout of Mekkah Street |

These are **assignment mockup values**, not a real current bus schedule. The arrival times precede the common displayed departure time, and the mockup includes locations that may be inconsistent with the route name. Retain the given values for visual reproduction unless the instructor specifies corrections.

<details>
<summary><strong>Worked example: building the ListView with the five entries</strong></summary>

Insert this as the body property of Scaffold.

```dart
body: ListView
(
  padding: const EdgeInsets.all(12),
  children: const
  [
    BusScheduleCard(
      date: '14 Sept 2023, 8:00 AM',
      arrivalTime: '7:00 AM',
      busNumber: '3',
      departure: 'Princess Sumaya University for Technology',
      destination: 'Al-Waha Circle',
    ),
    BusScheduleCard(
      date: '14 Sept 2023, 8:00 AM',
      arrivalTime: '7:05 AM',
      busNumber: '3',
      departure: 'Al-Waha Circle',
      destination: 'Harmeen Intersection',
    ),
    BusScheduleCard(
      date: '14 Sept 2023, 8:00 AM',
      arrivalTime: '7:10 AM',
      busNumber: '3',
      departure: 'Nexus Mall Koramangala',
      destination: '7th Circle',
    ),
    BusScheduleCard(
      date: '14 Sept 2023, 8:00 AM',
      arrivalTime: '7:15 AM',
      busNumber: '3',
      departure: 'Nexus Mall Koramangala',
      destination: '8th Circle',
    ),
    BusScheduleCard(
      date: '14 Sept 2023, 8:00 AM',
      arrivalTime: '7:18 AM',
      busNumber: '3',
      departure: 'Nexus Mall Koramangala',
      destination: 'At the Roundabout of Mekkah Street',
    ),
  ],
),
```

</details>

<details>
<summary><strong>Optional extension: separate data from the widget tree</strong></summary>

For a small fixed list, the reference implementation is simple enough. For a longer or dynamic schedule, introduce a ScheduleEntry model, store records in a List, and render them with ListView.builder. The model would hold date, arrivalTime, busNumber, departure and destination; the card remains the visual widget. This is optional, not required by Assignment 2.

</details>

- [ ] Five cards show the correct data.
- [ ] Cards scroll when necessary.
- [ ] Tapping QR Code navigates to the QR page.
- [ ] Back button returns to previous screen.

[Back to contents](#contents)

---

## 11. QR Code page

**Source:** [qr_code_page.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/lib/screens/qr_code_page.dart)

The current class name is `QRCodePage`. Use a StatelessWidget because neither image changes.

### Widget tree

```text
Scaffold
├── AppBar
│   └── leading: Back IconButton
├── body: Center
│   └── Column
│       ├── SizedBox(height: 15)
│       ├── Text('QR Code')
│       ├── SizedBox(height: 20)
│       ├── Image.asset (profile.png)
│       ├── SizedBox(height: 20)
│       └── Image.asset (QR.png)
└── BottomNavBar(currentIndex: 2)
```

### Main layout

<details>
<summary><strong>Reveal the body</strong></summary>

```dart
body: Center
(
  child: Column
  (
    children:
    [
      const SizedBox(height: 15),
      Text(
        'QR Code',
        style: GoogleFonts.robotoSlab(
          fontSize: 22,
          fontWeight: FontWeight.bold,
          color: Colors.black,
        ),
      ),
      const SizedBox(height: 20),
      Image.asset(
        'assets/images/profile.png',
        height: 125,
        width: 125,
      ),
      const SizedBox(height: 20),
      Image.asset(
        'assets/images/QR.png',
        height: 230,
        width: 230,
      ),
    ],
  ),
),
bottomNavigationBar: const BottomNavBar(currentIndex: 2),
```

Wrap the body in a scrollable layout if testing on a shorter screen exposes a vertical overflow; the reference uses a fixed Column. For the supplied QR file, no generation package is required.

</details>

<details>
<summary><strong>How to make the circular back button</strong></summary>

In the AppBar leading property, put an IconButton with a Container as its icon. Use BoxDecoration(shape: BoxShape.circle, border: Border.all(color: navy, width: 1.5)); the container's padding is 5 and its child is Icon(Icons.arrow_back, color: navy). onPressed calls Navigator.pop(context).

</details>

- [ ] Heading displays.
- [ ] Profile image displays, correct aspect ratio.
- [ ] QR image displays, correct capitalization of file path.
- [ ] Bottom bar is visible and Bus Schedule returns to the list.
- [ ] Back button returns to the previous screen.

[Back to contents](#contents)

---

## 12. Design reference and widgets

The table below consolidates the values used by the actual source. Use them as starting measurements, not pixel-perfect guarantees. Compare with the instructor's supplied reference on your target device.

| Design token | Reference value | Where used |
| --- | --- | --- |
| Navy | `Color(0xFF081B70)` | Back arrows, schedule title, nav icons and labels |
| Welcome blue | `Color(0xFF09248C)` | Welcome AppBar and buttons |
| Cyan | `Color(0xFF00ACD6)` | Bus number badges |
| White | `Colors.white` | Page backgrounds, button text |
| Grey | `Colors.grey` | Schedule dates and location text |
| Faded registration button | `Color.fromRGBO(26, 35, 126, 0.8)` | Agree & Continue |
| Roboto Slab | `GoogleFonts.robotoSlab()` | Titles, buttons, form, nav labels |
| Rounded border | `BorderRadius.circular(15)` | Schedule card |
| Card and page padding | 15 and 12 | Bus Schedule |
| Logo sizes | 180 (Welcome); 175 (Sign Up) | Logo assets |
| QR page image sizes | 125 profile, 230 QR | QR Code |

### Common styling decisions

- Use padding for distance between a widget's border and content; use margin for space outside the card.
- Use SizedBox for simple vertical and horizontal spacing.
- Use BoxDecoration to style the border and background of a Container. Do not set Container.color as well as decoration when decoration already supplies a color.
- Use constraints and wrapping instead of excessive fixed widths. Recheck on small displays.
- Text remains readable when font size and contrast are sufficient. If the grey schedule text looks too faint on your display, improve contrast while respecting the assignment mockup.
- All measurements are logical Flutter pixels.

### Example of code style

The repository generally uses separate-line opening brackets and multi-line widget trees. Be consistent, but remember that formatting does not change the program's behavior.

```dart
return Scaffold
(
  backgroundColor: Colors.white,
  body: Center
  (
    child: Text('Hello'),
  ),
);
```

[Back to contents](#contents)

---

## 13. Debugging and common errors

Read the first relevant exception in the Debug Console and check the file/line before changing unrelated code.

| Symptom | Likely reason | Fix |
| --- | --- | --- |
| Navigation icons do not change pages | onTap missing or the route is absent/mismatched | Register every route; use AppRoutes constants and onTap. |
| Could not find a generator for route | String differs from registered route, e.g. /qrCode vs /qr-code | Use AppRoutes.qrCode. |
| Undefined class QRCodePage | Class capitalization or import mismatch | Use the same declared class name in app_route.dart. |
| Data/card not visible; RenderFlex message | An inner Row with Expanded children receives unbounded width from its parent Row | Remove the extra Row, or bound it with an Expanded in the outer Row. |
| Yellow/black overflow bars | Widgets exceed the allocated width or height | Use Expanded for long location text, ListView for scrolling content, or appropriate constraints. |
| Unable to load asset | Incorrect path/case, missing image or asset declaration | Check assets/images/; confirm QR.png capitalization and pubspec indentation; run flutter pub get and restart if needed. |
| Password icon changes but text does not | Changing wrong boolean or missing setState | Toggle the correct state and bind obscureText to it. |
| Named parameters not accepted, or SDK solver fails | Local Dart or package versions incompatible | Check Flutter-bundled Dart version; use the compatible constructor alternative or supported SDK. |
| Bottom nav import not found | Folder differs from import path | In reference screens, use ../core/bottom_nav_bar.dart, not ../core/widgets/bottom_nav_bar.dart. |
| flutter test expects '0' and '+' | Generated counter test no longer matches the app | Replace the placeholder test with a schedule-card or page test. |

<details>
<summary><strong>Debugging challenge: explain the original card error</strong></summary>

Incorrect structure:

```dart
Row(
  children: [
    Row(
      children: [
        Expanded(child: Text('Departure')),
        Expanded(child: Text('Destination')),
      ],
    ),
  ],
)
```

In an ordinary horizontal Row layout, non-flex children can be measured with unbounded width. The inner Row does not know its finite remaining width, but its Expanded children need that width to allocate space.

Correct structure:

```dart
Row(
  children: [
    Expanded(child: Text('Departure')),
    Text('······→'),
    Expanded(child: Text('Destination')),
  ],
)
```

With a bounded outer layout, the single Row can calculate remaining width. Another valid approach is to constrain the nested Row using Expanded as its parent.

</details>

### Troubleshooting commands

```bash
flutter --version
flutter doctor
flutter pub get
flutter analyze
flutter run
```

If dependency or generated-build artifacts are stale, use `flutter clean` followed by `flutter pub get` and rerun the app. Do not make cleaning your first response to a Dart syntax error.

Use hot reload for most UI changes. Use hot restart or relaunch when changes to initial state, app initialization or asset configuration are not reflected.

[Back to contents](#contents)

---

## 14. Testing and final verification

The current [test/widget_test.dart](https://github.com/yousefammmar/mobile-assignment/blob/main/test/widget_test.dart) is still the Flutter starter counter test. It is not appropriate for this app, so passing all tests has not been verified.

### Manual test checklist

| Test | Action | Expected result |
| --- | --- | --- |
| T01 | Launch app | Welcome page and logo visible |
| T02 | Tap Login | Bus Schedule page visible |
| T03 | Tap QR code | QR title, two images and bottom bar visible |
| T04 | Tap Bus schedule from QR | Returns to existing schedule page |
| T05 | Tap Back from Schedule entered via Login | Welcome page returns |
| T06 | Tap Create new account | Five fields and instructions visible |
| T07 | Enter text in password and toggle eye | Password visibility toggles |
| T08 | Enter confirmation and toggle eye | Confirmation changes independently |
| T09 | Tap Agree & Continue | Bus Schedule page opens |
| T10 | Inspect both bottom bars | Chat, schedule, QR, settings all present |
| T11 | Scroll schedule/form | All items accessible without overflow |
| T12 | Rotate or use smaller screen | Check for clipping and adjust layout if needed |

### Automated widget test example

Start by replacing the generated counter test with a component test. The following test isolates the bus card, so it does not depend on the Google Fonts screen layouts.

<details>
<summary><strong>Reveal a proposed test/widget_test.dart</strong></summary>

```dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:psut_mybus/core/bus_schedule_card.dart';

void main()
{
  testWidgets('Bus card displays the supplied record', (tester) async
  {
    await tester.pumpWidget(
      const MaterialApp(
        home: Scaffold(
          body: BusScheduleCard(
            date: '14 Sept 2023, 8:00 AM',
            arrivalTime: '7:00 AM',
            busNumber: '3',
            departure: 'Princess Sumaya University for Technology',
            destination: 'Al-Waha Circle',
          ),
        ),
      ),
    );

    expect(find.text('14 Sept 2023, 8:00 AM'), findsOneWidget);
    expect(find.text('Arriving 7:00 AM'), findsOneWidget);
    expect(find.text('3'), findsOneWidget);
    expect(find.text('Princess Sumaya University for Technology'),
        findsOneWidget);
    expect(find.text('Al-Waha Circle'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });
}
```

Run `flutter test`. This is a proposed example, not an executed test result. Additional tests can check navigation and password toggles; for reliable offline UI tests, ensure fonts are available from local assets or configured appropriately.

</details>

### Final commands

```bash
flutter analyze
flutter test
flutter run
```

- [ ] Review all analyzer errors and important warnings.
- [ ] Replace the old counter test.
- [ ] Run the new tests.
- [ ] Execute T01–T12 on a simulator.
- [ ] Compare all four pages against the supplied design.
- [ ] Confirm the source code and assets are committed if a Git repository submission is required.

[Back to contents](#contents)

---

## 15. Self-assessment and next steps

Try answering the following before opening each answer.

<details>
<summary><strong>Q1. What is the difference between StatelessWidget and StatefulWidget?</strong></summary>

StatelessWidget rebuilds from its immutable configuration; StatefulWidget has associated State that can change during the widget's lifetime. Example: the QR page is static, but Sign Up toggles password visibility.

</details>

<details>
<summary><strong>Q2. Why is the navigation bar inside core?</strong></summary>

It is shared by different screens. Passing currentIndex lets the same widget render the appropriate selected tab without duplicating the implementation.

</details>

<details>
<summary><strong>Q3. Where is the schedule data stored?</strong></summary>

In the ListView children in bus_schedule_page.dart. Each call to BusScheduleCard supplies five field values. bus_schedule_card.dart defines the presentation of a record, not the data list.

</details>

<details>
<summary><strong>Q4. Why does one long row need Expanded?</strong></summary>

To let long locations use the remaining bounded horizontal space and wrap instead of claiming their natural width and overflowing.

</details>

<details>
<summary><strong>Q5. How does setState update a password field?</strong></summary>

It changes the boolean bound to obscureText and tells Flutter to rebuild the UI. The suffix icon also changes because it depends on that boolean.

</details>

<details>
<summary><strong>Q6. Why use AppRoutes.qrCode instead of typing a string?</strong></summary>

There is one source of truth for the route name. It avoids mismatches, typos and repeated strings.

</details>

<details>
<summary><strong>Q7. Does displaying QR.png mean that the app validates a student's identity?</strong></summary>

No. It only displays a static image. Real authentication and verifiable ticket generation would require additional functionality, which is outside the assignment scope.

</details>

<details>
<summary><strong>Q8. How would you add a sixth bus schedule?</strong></summary>

Add another BusScheduleCard to the page's ListView children with the new data. You should not need to modify the reusable card itself.

</details>

### Optional learning challenges

- Add a sixth schedule entry and confirm it scrolls into view, then restore the five required entries.
- Change the navy color centrally in a shared constants file.
- Refactor the repeated back button into a reusable component without changing routes.
- Create a simple model class and ListView.builder for a dynamic schedule.
- Add input validation and test it as a separate exercise. Do not mistake navigation-only UI for secure registration.

### Repository limitations and improvement notes

The reference source provides the four requested UI screens, named route navigation, shared widgets, static assets and schedule records. The following are not verified or are intentionally incomplete:

- Login and Agree & Continue do not authenticate or validate the fields.
- Chat and Settings are placeholders.
- The QR code and bus schedule are static.
- Some colors and labels vary slightly across screens; exact screenshot matching depends on the device, fonts and layout.
- The QR page uses a fixed vertical Column; smaller screens may need scrolling.
- BottomNavBar's return logic relies on QR Code being opened from Bus Schedule.
- The generated widget test is outdated; replace it before claiming test success.
- The project was reviewed from GitHub source, not built or run in this guide's environment.

### Useful references

- [Reference source repository](https://github.com/yousefammmar/mobile-assignment)
- [Flutter: Learn Flutter](https://docs.flutter.dev/get-started/learn-flutter)
- [Flutter: Widget catalog](https://docs.flutter.dev/ui/widgets)
- [Dart: Constructors](https://dart.dev/language/constructors)
- [Google Fonts package](https://pub.dev/packages/google_fonts)

**Completion milestone:** You should be able to rebuild all four screens from your own code, explain every major widget, describe the navigation stack, and troubleshoot a missing asset or layout error without relying on a copied solution.

[Back to contents](#contents)

