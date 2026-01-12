import 'package:flutter/material.dart';
import 'features/auth/signin.dart';

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'AI Education App - Sample',
      theme: ThemeData(primarySwatch: Colors.indigo),
      home: const SignInScreen(),
    );
  }
}
