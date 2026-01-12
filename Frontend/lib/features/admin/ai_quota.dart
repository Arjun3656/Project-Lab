import 'package:flutter/material.dart';
import '../../core/api.dart';

class AIQuotaScreen extends StatefulWidget {
  const AIQuotaScreen({super.key});

  @override
  State<AIQuotaScreen> createState() => _AIQuotaScreenState();
}

class _AIQuotaScreenState extends State<AIQuotaScreen> {
  Map<String, dynamic>? _data;
  bool _loading = false;

  Future<void> _load() async {
    setState(() => _loading = true);
    try {
      final res = await Api.getAiUsage();
      setState(() => _data = res);
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Error: $e')));
    } finally {
      setState(() => _loading = false);
    }
  }

  @override
  void initState() {
    super.initState();
    _load();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('AI Quotas (Admin)')),
      body: _loading ? const Center(child: CircularProgressIndicator()) : Padding(
        padding: const EdgeInsets.all(16.0),
        child: _data == null ? const Text('No data') : Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text('Range: ${_data!['range'] ?? {}}'),
          const SizedBox(height: 12),
          const Text('Totals:'),
          const SizedBox(height: 8),
          ...(_data!['totals'] as Map<String, dynamic>).entries.map((e) => Text('${e.key}: ${e.value} tokens'))
        ]),
      ),
    );
  }
}
