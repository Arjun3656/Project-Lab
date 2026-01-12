import 'package:flutter/material.dart';
import '../../core/services/auth_service.dart';
import 'role_selection.dart';
import '../courses/course_list.dart';

class SignupScreen extends StatefulWidget {
  const SignupScreen({super.key});

  @override
  State<SignupScreen> createState() => _SignupScreenState();
}

class _SignupScreenState extends State<SignupScreen> {
  final _email = TextEditingController();
  final _password = TextEditingController();
  bool _loading = false;
  String _role = 'student';

  Future<void> _pickRole() async {
    final choice = await Navigator.push<String?>(context, MaterialPageRoute(builder: (_) => const RoleSelectionScreen()));
    if (choice != null) setState(() => _role = choice);
  }

  Future<void> _submit() async {
    setState(() => _loading = true);
    try {
      final profile = await AuthService.signUp(_email.text.trim(), _password.text, _role);
      if (mounted) Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => CourseListScreen(profile: profile)));
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Sign up failed: $e')));
    } finally {
      setState(() => _loading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Sign Up')),
      body: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            TextField(controller: _email, decoration: const InputDecoration(labelText: 'Email')),
            TextField(controller: _password, decoration: const InputDecoration(labelText: 'Password'), obscureText: true),
            const SizedBox(height: 12),
            Row(children: [
              const Text('Role: '),
              Text(_role),
              const SizedBox(width: 8),
              TextButton(onPressed: _pickRole, child: const Text('Change'))
            ]),
            const SizedBox(height: 12),
            ElevatedButton(onPressed: _loading ? null : _submit, child: _loading ? const CircularProgressIndicator() : const Text('Create account')),
            const SizedBox(height: 12),
            TextButton(onPressed: () => Navigator.pop(context), child: const Text('Back to sign in')),
          ],
        ),
      ),
    );
  }
}
