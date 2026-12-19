import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import '../core/bottom_nav_bar.dart';
import '../core/bus_schedule_card.dart';

class BusSchedulePage extends StatelessWidget
{
  const BusSchedulePage({super.key});

  @override
  Widget build(context)
  {
    return Scaffold
    (
      backgroundColor: Colors.white,

      appBar: AppBar
      (
        backgroundColor: Colors.white,
        centerTitle: true,
        toolbarHeight: 80,

        leading: IconButton
        (
          onPressed: ()
          {
            Navigator.pop(context);
          },

          icon: Container
          (
            padding: const EdgeInsets.all(5),
            decoration: BoxDecoration(
              shape: BoxShape.circle,
              border: Border.all(
                color: const Color(0xFF081B70),
                width: 1.5,
              ),
            ),

            child: const Icon(
              Icons.arrow_back,
              color: Color(0xFF081B70),
            ),
          ),
        ),

        title: Column
        (
          children:
          [
            Text(
              'Bus Schedule',
              style: GoogleFonts.robotoSlab(
                fontSize: 20,
                fontWeight: FontWeight.bold,
                color: Colors.black,
              ),
            ),

            Text(
              'Madinah Line',
              style: GoogleFonts.robotoSlab(
                fontSize: 24,
                fontWeight: FontWeight.bold,
                color: const Color(0xFF081B70),
              ),
            ),
          ],
        ),
      ),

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

      bottomNavigationBar: const BottomNavBar(currentIndex: 1),
    );
  }
}