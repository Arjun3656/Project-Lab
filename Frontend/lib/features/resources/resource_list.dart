import 'package:flutter/material.dart';
import '../../core/api.dart';
import '../../widgets/app_scaffold.dart';

class ResourceListScreen extends StatefulWidget {
  const ResourceListScreen({super.key});

  @override
  _ResourceListScreenState createState() => _ResourceListScreenState();
}

class _ResourceListScreenState extends State<ResourceListScreen> {
  List<dynamic> _resources = [];
  bool _loading = false;

  @override
  void initState() {
    super.initState();
    _fetch();
  }

  Future<void> _fetch() async {
    setState(() => _loading = true);
    try {
      final r = await Api.getResources();
      setState(() => _resources = r);
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Error: $e')));
    }
    setState(() => _loading = false);
  }

  @override
  Widget build(BuildContext context) {
    return AppScaffold(
      title: 'Resources',
      currentIndex: 2,
      body: _loading ? const Center(child: CircularProgressIndicator()) : ListView.builder(itemCount: _resources.length, itemBuilder: (ctx, i) {
        final res = _resources[i];
        return ListTile(title: Text(res['title'] ?? 'Untitled'), subtitle: Text(res['description'] ?? ''));
      }),
    );
  }
}
