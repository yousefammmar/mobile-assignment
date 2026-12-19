import 'package:flutter/material.dart';
import '../routes/app_route.dart';
import 'package:google_fonts/google_fonts.dart';
import '../core/bottom_nav_bar.dart';
class BusSchedulePage extends StatefulWidget
{
  @override
  State<StatefulWidget> createState()=>_BusSchedulePage();

}

class _BusSchedulePage extends State<BusSchedulePage> {
  @override
  Widget build(BuildContext context) {
    // TODO: implement build
    return Scaffold
    (
      appBar: AppBar(title:Text("Bus Schedule Page")),

      bottomNavigationBar: const BottomNavBar(currentIndex: 1),
    );
  }
}