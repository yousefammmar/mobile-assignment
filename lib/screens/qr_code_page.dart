import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import '../core/bottom_nav_bar.dart';

class QRCodePage extends StatelessWidget
{
  const QRCodePage({super.key});
  @override 
  Widget build (context)
  {
    return Scaffold
    (
      backgroundColor: Colors.white,
      appBar: AppBar
      (
        backgroundColor: Colors.white,
        leading: IconButton(onPressed: ()
        {
          Navigator.pop(context);
        },
        icon: 
          Container
            (
              padding: EdgeInsets.all(5),
              decoration: BoxDecoration
              (
                shape: BoxShape.circle,
                border: Border.all
                (
                  color: Color(0xFF081B70),
                  width: 1.5
                )
              ),
              child:Icon
              (
                Icons.arrow_back,
                color: Color(0xFF081B70),
              )
            ), 
          )
      ),
      body:Center
      (
        child:Column
        (
          children: 
          [
            SizedBox(height:15),
            //1-QR CODE TEXT
            Text
            (
              'QR Code',
              style:GoogleFonts.robotoSlab
              (
                fontSize:22,
                fontWeight: FontWeight.bold,
                color: Colors.black 
              )
            ),
            const SizedBox(height: 20),

            //2-Profile inage 
            Image.asset(
              'assets/images/profile.png',
              height: 125,
              width: 125,
            ),
            //3-QR image
            const SizedBox(height: 20),
            Image.asset(
              'assets/images/QR.png',
              height: 230,
              width: 230,
            ),
          ],
        )
      ),
      bottomNavigationBar: const BottomNavBar(currentIndex: 2),
    );
  }
}