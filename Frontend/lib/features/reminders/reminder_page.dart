import 'package:flutter/material.dart';

class ReminderPage extends StatefulWidget {
  const ReminderPage({super.key});

  @override
  State<ReminderPage> createState() => _ReminderPageState();
}

class _ReminderPageState extends State<ReminderPage> {
  final List<Map<String, dynamic>> _reminders = [];

  void _addReminder() async {
    final titleCtrl = TextEditingController();
    DateTime? selected;
    final result = await showDialog<Map<String, dynamic>>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: const Text('Add Reminder'),
        content: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            TextField(controller: titleCtrl, decoration: const InputDecoration(labelText: 'Title')),
            const SizedBox(height: 8),
            ElevatedButton(
              onPressed: () async {
                final picked = await showDatePicker(
                  context: ctx,
                  initialDate: DateTime.now(),
                  firstDate: DateTime.now().subtract(const Duration(days: 365)),
                  lastDate: DateTime.now().add(const Duration(days: 365 * 5)),
                );
                if (picked != null) selected = picked;
              },
              child: const Text('Pick Date'),
            )
          ],
        ),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('Cancel')),
          ElevatedButton(
            onPressed: () {
              final title = titleCtrl.text.trim();
              if (title.isEmpty || selected == null) return;
              Navigator.pop(ctx, {'title': title, 'date': selected!.toIso8601String()});
            },
            child: const Text('Add'),
          )
        ],
      ),
    );

    if (result != null) {
      setState(() {
        _reminders.add(result);
      });
    }
  }

  void _deleteReminder(int i) {
    setState(() {
      _reminders.removeAt(i);
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Reminders')),
      body: _reminders.isEmpty
          ? const Center(child: Text('No reminders yet. Tap + to create one.'))
          : ListView.builder(
              padding: const EdgeInsets.all(16),
              itemCount: _reminders.length,
              itemBuilder: (ctx, i) {
                final r = _reminders[i];
                return Card(
                  child: ListTile(
                    title: Text(r['title'] ?? ''),
                    subtitle: Text(r['date'] ?? ''),
                    trailing: IconButton(icon: const Icon(Icons.delete), onPressed: () => _deleteReminder(i)),
                  ),
                );
              },
            ),
      floatingActionButton: FloatingActionButton(
        onPressed: _addReminder,
        child: const Icon(Icons.add_alert),
        tooltip: 'Add Reminder',
      ),
    );
  }
}
