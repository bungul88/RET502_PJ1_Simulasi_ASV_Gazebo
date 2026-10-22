import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/setya1/Downloads/asv_ws/asv_ws/install/obstacle_sim'
