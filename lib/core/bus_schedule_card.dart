import 'package:flutter/material.dart';

class BusScheduleCard extends StatelessWidget
{
  final String _date;
  final String _arrivalTime;
  final String _busNumber;
  final String _departure;
  final String _destination;

  const BusScheduleCard({super.key, required this._date, required this._arrivalTime, required this._busNumber, required this._departure, required this._destination});
  @override 
  Widget build (context)
  {
    return Container
    (
      margin: EdgeInsets.only(bottom:8),
      padding: EdgeInsets.all(15),
      decoration: BoxDecoration
      (
        color:Colors.white,
        borderRadius: BorderRadius.circular(15),
        border: Border.all
        (
          color: Colors.blueGrey.shade500
        )
      ),
      child: Column
      (
        children:
        [
          Row
          (
            mainAxisAlignment: MainAxisAlignment.spaceAround,
            children:
            [
              Text(
                _date,
                style: const TextStyle(
                  color: Colors.grey,
                  fontSize: 12,
                ),
              ),

              Text(
                'Arriving $_arrivalTime',
                style: const TextStyle(
                  color: Colors.grey,
                  fontSize: 12,
                ),
              ),
            ]
          ),
          SizedBox(height: 15,),
          Row
          (
            crossAxisAlignment: CrossAxisAlignment.start,
            children: 
            [
              Row
              (
                crossAxisAlignment:CrossAxisAlignment.start,
                children:
                [
                  Icon
                  (
                    Icons.directions_bus,
                    color: Color(0xFF081B70),
                    size:20,
                  ),
                  SizedBox(width: 10,),
                  Container
                  (
                    width:55,
                    decoration: BoxDecoration
                    (
                      color:Color(0xFF00ACD6),
                      borderRadius:BorderRadius.circular(10), 
                    ),
                    alignment: Alignment.center,
                    child: Text(_busNumber),
                  ),
                  SizedBox(width: 10),

                  Expanded(
                    child: Text(
                      _departure,
                      style: const TextStyle(
                        color: Colors.grey,
                        fontSize: 13,
                      ),
                    ),
                  ),

                  const Text(
                    '······→',
                    style: TextStyle(color: Colors.grey),
                  ),

                  const SizedBox(width: 8),

                  Expanded(
                    child: Text(
                      _destination,
                      style: const TextStyle(
                        color: Colors.grey,
                        fontSize: 13,
                      ),
                    ),
                  )
                ]
              )
            ],
          )
        ]
      ),
    );
  }

}