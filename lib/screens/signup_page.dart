import 'package:flutter/material.dart';
import '../routes/app_route.dart';
import 'package:google_fonts/google_fonts.dart';
class SignUpPage extends StatefulWidget
{
  @override
  State<StatefulWidget> createState()=>_SignupPage();

}

class _SignupPage extends State<SignUpPage> {
  @override
  Widget build(BuildContext context) {
    // TODO: implement build
    return Scaffold
    (
      appBar: AppBar(title:Text("Signup Page")),
    );
  }
}