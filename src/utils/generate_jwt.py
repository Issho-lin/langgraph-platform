'''
Author: linqibin
Date: 2025-08-13 10:02:02
LastEditors: linqibin
LastEditTime: 2025-08-13 10:08:39
Description: 

Copyright (c) 2025 by 智慧空间研究院/金地空间科技, All Rights Reserved. 
'''
import time 
from cryptography.hazmat.primitives.serialization  import load_pem_private_key 
from cryptography.hazmat.primitives.asymmetric.ed25519  import Ed25519PrivateKey
import jwt  # PyJWT >= 2.0.0 已支持 EdDSA[5]()
 
# 注意：真实私钥需完整PEM格式（此处示例被截断）
PRIVATE_KEY = b"""-----BEGIN PRIVATE KEY-----
MC4CAQAwBQYDK2VwBCIEICZlcwbh6JAbq7V5EnBn6gmAHedQjAkIF8rBoPS8ro4b 
-----END PRIVATE KEY-----"""
 
PROJECT_ID = "24TQH7AHW4"
KEY_ID = "KC5BTC23UV"
 
def generate_jwt() -> str:
    # 1. 加载PKCS#8格式的Ed25519私钥 
    private_key: Ed25519PrivateKey = load_pem_private_key(
        PRIVATE_KEY, 
        password=None
    )
    
    # 2. 构造Header和Payload 
    header = {"alg": "EdDSA", "kid": KEY_ID}
    iat = int(time.time())  - 30  # 提前30秒防时钟偏差 
    payload = {
        "sub": PROJECT_ID,
        "iat": iat,
        "exp": iat + 900  # 15分钟有效期
    }
    
    # 3. 用PyJWT生成Token 
    return jwt.encode( 
        payload,
        private_key,
        algorithm="EdDSA",
        headers=header 
    )
 
# 使用示例
if __name__ == "__main__":
    try:
        token = generate_jwt()
        print("Generated JWT:", token)
    except Exception as e:
        print(f"Error: {str(e)}")