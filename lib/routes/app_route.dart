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
    signup: (context) =>  SignUpPage(),
    busSchedule: (context) =>  BusSchedulePage(),
    // qrCode: (context) =>  QRCodePage(),
  };
}