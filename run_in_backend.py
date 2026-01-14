import sys
sys.path.insert(0, 'Backend')
import runpy
runpy.run_path('Backend/scripts/local_test_password_verify.py', run_name='__main__')
print('done')
