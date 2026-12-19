import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import '../routes/app_route.dart';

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
    final fieldStyle = GoogleFonts.robotoSlab
    (
      fontSize: 17,
    );
    final hint = GoogleFonts.robotoSlab
    (
      fontSize: 17,
      color: Colors.black54,
    );
    final note = GoogleFonts.robotoSlab
    (
      fontSize: 14,
      color: Colors.black54,
    );
    return Scaffold
    (
      backgroundColor: Color(0xFF081B70),
      body: SafeArea
      (
        bottom: false,
        child: Container
        (
          color: Colors.white,
          child: Stack
          (
            children:
            [
              Positioned
              (
                top: 75,
                left: -80,
                child: Image.asset
                (
                  'assets/images/logo.png',
                  width: 175,
                  height: 175,
                ),
              ),
              Positioned
              (
                bottom: -10,
                right: -90,
                child: Image.asset
                (
                  'assets/images/logo.png',
                  width: 175,
                  height: 175,
                ),
              ),
              Container
              (
                color: Colors.white38,
              ),
              ListView
              (
                padding: EdgeInsets.symmetric
                (
                  horizontal: 32,
                  vertical: 12,
                ),
                children:
                [
                  Row
                  (
                    children:
                    [
                      IconButton
                      (
                        onPressed: ()
                        {
                          Navigator.pop(context);
                        },
                        icon: Container
                        (
                          padding: EdgeInsets.all(5),
                          decoration: BoxDecoration
                          (
                            shape: BoxShape.circle,
                            border: Border.all
                            (
                              color: Color(0xFF081B70),
                              width: 1.5,
                            ),
                          ),
                          child: Icon
                          (
                            Icons.arrow_back,
                            color: Color(0xFF081B70),
                          ),
                        ),
                      ),
                    ],
                  ),
                  SizedBox(height: 65),
                  Text
                  (
                    'Sign up',
                    textAlign: TextAlign.center,
                    style: GoogleFonts.robotoSlab
                    (
                      fontSize: 31,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                  SizedBox(height: 70),
                  TextField
                  (
                    style: fieldStyle,
                    decoration: InputDecoration
                    (
                      hintText: 'Name (First & Last Name) :',
                      hintStyle: hint,
                      border: OutlineInputBorder(),
                    ),
                  ),
                  SizedBox(height: 10),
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
                  Text
                  (
                    'Make sure it matches the name on your student ID.',
                    style: note,
                  ),
                  SizedBox(height: 14),
                  TextField
                  (
                    style: fieldStyle,
                    keyboardType: TextInputType.emailAddress,
                    decoration: InputDecoration
                    (
                      hintText: 'University Email:',
                      hintStyle: hint,
                      border: OutlineInputBorder(),
                    ),
                  ),
                  SizedBox(height: 6),
                  Text
                  (
                    'We will email you any important notifications regarding the bus.',
                    style: note,
                  ),
                  SizedBox(height: 14),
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
                          _hidePassword
                            ? Icons.visibility
                            : Icons.visibility_off,
                          color: Colors.grey,
                        ),
                      ),
                    ),
                  ),
                  SizedBox(height: 12),
                  TextField
                  (
                    style: fieldStyle,
                    obscureText: _hideConfirm,
                    decoration: InputDecoration
                    (
                      hintText: 'Re-confirm Password',
                      hintStyle: hint,
                      border: OutlineInputBorder(),
                      suffixIcon: IconButton
                      (
                        onPressed: ()
                        {
                          setState(()
                          {
                            _hideConfirm = !_hideConfirm;
                          });
                        },
                        icon: Icon
                        (
                          _hideConfirm
                            ? Icons.visibility
                            : Icons.visibility_off,
                          color: Colors.grey,
                        ),
                      ),
                    ),
                  ),
                  SizedBox(height: 48),
                  ElevatedButton
                  (
                    style: ElevatedButton.styleFrom
                    (
                      elevation: 0,
                      padding: EdgeInsets.all(13),
                      backgroundColor: Color.fromRGBO(26, 35, 126, 0.8),
                    ),
                    onPressed: ()
                    {
                      Navigator.pushNamed
                      (
                        context,
                        AppRoutes.busSchedule,
                      );
                    },
                    child: Text
                    (
                      'Agree & Continue',
                      style: GoogleFonts.robotoSlab
                      (
                        color: Colors.white,
                        fontSize: 24,
                      ),
                    ),
                  ),
                  SizedBox(height: 45),
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }
}