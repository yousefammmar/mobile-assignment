import "package:flutter/material.dart";
import "../routes/app_route.dart";
import 'package:google_fonts/google_fonts.dart';

class LandingPage extends StatelessWidget {
  const LandingPage({super.key});

  @override
  Widget build (context)
  {
    return 
    Scaffold
    (
      appBar: AppBar
      (
        backgroundColor: Color(0xFF09248C),
      ), 
      body:
      SafeArea(
        child: Center(
          child: Padding(
            padding: const EdgeInsets.all(20),
            child: Column
            (
              mainAxisAlignment: MainAxisAlignment.center,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children:
              [
                SizedBox(height:20),
                Image.asset
                (
                  'assets/images/logo.png',
                  height: 180,
                  fit:BoxFit.contain,
                ),
                SizedBox(height: 20,),
                Text
                (
                  'PSUT MyBus',
                  textAlign: TextAlign.center,
                  style: GoogleFonts.robotoSlab
                  (
                    fontSize: 36,
                    fontWeight: FontWeight.bold,
                    color:Colors.black
                  ),
                ),
                SizedBox(height: 20,),
                ElevatedButton(
                  style:ElevatedButton.styleFrom
                  (
                    backgroundColor:Color(0xFF09248C),
                    elevation: 10,
                    minimumSize: const Size(double.infinity, 55),
                  ),
                  onPressed: ()
                  {
                    Navigator.pushNamed(context, AppRoutes.busSchedule);
                  },
                  child: Text
                  (
                    "Login", 
                    style:GoogleFonts.robotoSlab
                    (
                      fontSize: 26,
                      color: Colors.white
                    )
                  )
                ),
                SizedBox(height: 20,),
                OutlinedButton(
                  style:OutlinedButton.styleFrom
                  (
                    backgroundColor:Color(0xFF09248C),
                    side:BorderSide.none,
                    minimumSize: const Size(double.infinity, 55),
                  ),
                  onPressed: ()
                  {
                    Navigator.pushNamed(context, AppRoutes.signup);
                  },
                  child: Text
                  (
                    "Create new account", 
                    style:GoogleFonts.robotoSlab
                    (
                      fontSize: 26,
                      color: Colors.white
                    )
                  )
                ),
              ],
            ),
          ),
        ),
      )
    );
  }
}