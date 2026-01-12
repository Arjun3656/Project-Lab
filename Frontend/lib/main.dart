import 'package:flutter/material.dart';
import 'app.dart';
import 'core/api.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Api.init();
  runApp(const MyApp());
} 
