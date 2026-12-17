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