import 'package:flutter/material.dart';

class TaskPage extends StatefulWidget {
  const TaskPage({super.key});

  @override
  State<TaskPage> createState() => _TaskPageState();
}

class _TaskPageState extends State<TaskPage> {
  final List<Map<String, dynamic>> _tasks = [];

  void _addTask() async {
    final result = await showDialog<Map<String, dynamic>>(
      context: context,
      builder: (ctx) {
        final titleCtrl = TextEditingController();
        final descCtrl = TextEditingController();
        return AlertDialog(
          title: const Text('Add Task'),
          content: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextField(controller: titleCtrl, decoration: const InputDecoration(labelText: 'Title')),
              TextField(controller: descCtrl, decoration: const InputDecoration(labelText: 'Description')),
            ],
          ),
          actions: [
            TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('Cancel')),
            ElevatedButton(
              onPressed: () {
                if (titleCtrl.text.trim().isEmpty) return;
                Navigator.pop(ctx, {'title': titleCtrl.text.trim(), 'description': descCtrl.text.trim(), 'done': false});
              },
              child: const Text('Add'),
            )
          ],
        );
      },
    );
    if (result != null) {
      setState(() {
        _tasks.add(result);
      });
    }
  }

  void _toggleDone(int idx) {
    setState(() {
      _tasks[idx]['done'] = !_tasks[idx]['done'];
    });
  }

  void _deleteTask(int idx) {
    setState(() {
      _tasks.removeAt(idx);
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Tasks')),
      body: _tasks.isEmpty
          ? const Center(child: Text('No tasks yet. Tap + to add one.'))
          : ListView.builder(
              padding: const EdgeInsets.all(16),
              itemCount: _tasks.length,
              itemBuilder: (ctx, i) {
                final t = _tasks[i];
                return Card(
                  child: ListTile(
                    leading: Checkbox(value: t['done'] as bool, onChanged: (_) => _toggleDone(i)),
                    title: Text(t['title'] ?? ''),
                    subtitle: t['description'] != null && t['description'].isNotEmpty ? Text(t['description']) : null,
                    trailing: IconButton(icon: const Icon(Icons.delete), onPressed: () => _deleteTask(i)),
                  ),
                );
              },
            ),
      floatingActionButton: FloatingActionButton(
        onPressed: _addTask,
        child: const Icon(Icons.add),
        tooltip: 'Add Task',
      ),
    );
  }
}
