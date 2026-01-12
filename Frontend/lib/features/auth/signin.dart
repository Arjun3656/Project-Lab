import 'package:flutter/material.dart';
import '../../core/api.dart';
import '../courses/course_list.dart';

class SignInScreen extends StatefulWidget {
  const SignInScreen({super.key});
  @override
  _SignInScreenState createState() => _SignInScreenState();
}

class _SignInScreenState extends State<SignInScreen> {
  final _email = TextEditingController();
  final _password = TextEditingController();
  bool _loading = false;
  bool _isSignup = false;
  String _role = 'student';

  Future<void> _submit() async {
    setState(() => _loading = true);
    try {
      if (_isSignup) {
        final res = await Api.signup(_email.text, _password.text, _role);
        if (res['access_token'] != null) {
          Api.token = res['access_token'];
        }
      } else {
        final res = await Api.login(_email.text, _password.text);
        if (res['access_token'] != null) {
          Api.token = res['access_token'];
        } else {
          ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Login failed')));
          setState(() => _loading = false);
          return;
        }
      }
      final profile = await Api.me();
      Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => CourseListScreen(profile: profile)));
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Error: $e')));
    }
    setState(() => _loading = false);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Sign In / Sign Up')),
      body: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            TextField(controller: _email, decoration: const InputDecoration(labelText: 'Email')),
            TextField(controller: _password, decoration: const InputDecoration(labelText: 'Password'), obscureText: true),
            const SizedBox(height: 12),
            Row(children: [
              const Text('Signup'),
              Switch(value: _isSignup, onChanged: (v) => setState(() => _isSignup = v)),
              const SizedBox(width: 12),
              if (_isSignup)
                DropdownButton<String>(value: _role, items: const [DropdownMenuItem(value: 'student', child: Text('student')), DropdownMenuItem(value: 'teacher', child: Text('teacher'))], onChanged: (v) => setState(() => _role = v ?? 'student'))
            ]),
            const SizedBox(height: 12),
            ElevatedButton(onPressed: _loading ? null : _submit, child: _loading ? const CircularProgressIndicator() : Text(_isSignup ? 'Sign Up' : 'Sign In')),
          ],
        ),
      ),
    );
  }
}
