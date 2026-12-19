import "package:flutter/material.dart";
import 'package:google_fonts/google_fonts.dart';
import '../routes/app_route.dart';
class BottomNavBar extends StatelessWidget
{
  final int currentIndex;
  const BottomNavBar(
    {
      super.key,
      required this.currentIndex,
    }
  );
  @override
  Widget build(context)
  {
    return BottomNavigationBar
    (
      currentIndex: currentIndex,
      type: BottomNavigationBarType.fixed,
      backgroundColor: Colors.white,
      selectedItemColor: Color(0xFF081B70),
      unselectedItemColor: Color(0xFF081B70),
      selectedFontSize: 11,
      unselectedFontSize: 11,
      selectedLabelStyle: GoogleFonts.robotoSlab(),
      unselectedLabelStyle: GoogleFonts.robotoSlab(),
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
      items: 
      [
        BottomNavigationBarItem
        (
          icon: Icon(Icons.forum),
          label:'Chat'
        ),
        BottomNavigationBarItem
        (
          icon: Icon(Icons.menu_book),
          label:'Bus schedule'
        ),
        BottomNavigationBarItem
        (
          icon: Stack
          (
            alignment:Alignment.center,
            children: 
            [
              Icon( Icons.crop_free,size: 30,),
              Icon(Icons.view_week,size:20)
            ]
          ),
          label:'QR code'
        ),
        BottomNavigationBarItem
        (
          icon: Icon(Icons.settings),
          label:'Settings'
        ),


      ],
    );
  }
  
}