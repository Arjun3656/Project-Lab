import 'package:flutter/material.dart';
import '../../core/api.dart';

class ScanScreen extends StatefulWidget {
  const ScanScreen({super.key});

  @override
  State<ScanScreen> createState() => _ScanScreenState();
}

class _ScanScreenState extends State<ScanScreen> {
  final TextEditingController _scannedCtrl = TextEditingController();
  String? _answer;
  bool _loading = false;

  Future<void> _solve() async {
    final text = _scannedCtrl.text.trim();
    if (text.isEmpty) return;
    setState(() { _loading = true; _answer = null; });
    try {
      final res = await Api.askAI(text);
      setState(() { _answer = res['answer'] ?? res.toString(); });
    } catch (e) {
      setState(() { _answer = 'Error: $e'; });
    } finally {
      setState(() { _loading = false; });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Scan to Solve')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            const Text('Paste or enter scanned question text below, then tap Solve.'),
            const SizedBox(height: 12),
            TextField(controller: _scannedCtrl, maxLines: 6, decoration: const InputDecoration(border: OutlineInputBorder(), hintText: 'Scanned text...')),
            const SizedBox(height: 12),
            ElevatedButton(onPressed: _loading ? null : _solve, child: _loading ? const SizedBox(height: 16, width: 16, child: CircularProgressIndicator(strokeWidth: 2)) : const Text('Solve')),
            const SizedBox(height: 12),
            if (_answer != null) Expanded(child: SingleChildScrollView(child: Card(child: Padding(padding: const EdgeInsets.all(12), child: Text(_answer!))))),
          ],
        ),
      ),
    );
  }
}
