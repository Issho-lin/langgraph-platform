'''
Author: linqibin
Date: 2025-08-13 10:47:18
LastEditors: linqibin
LastEditTime: 2025-08-13 10:49:20
Description: 

Copyright (c) 2025 by 智慧空间研究院/金地空间科技, All Rights Reserved. 
'''
from datetime import datetime

def get_current_time():
    """Get current time."""
    now = datetime.now()
    current_time = now.strftime("%Y-%m-%d %H:%M:%S")
    return current_time