# QACMF Web管理界面使用说明

## 快速启动

### 1. 启动服务

在项目根目录运行：

```bash
python run.py
```

服务将在 http://localhost:5001 启动（默认端口5001，避免与macOS AirPlay冲突）

### 2. 默认账户

系统预设了以下测试账户：

| 角色 | 用户名 | 密码 | 权限说明 |
|------|--------|------|----------|
| 超级管理员 | crystal-tenso | admin123 | 系统最高权限，系统管理功能仅中文显示 |
| 开发者 | developer1 | dev123 | 提交和管理加密算法 |
| 普通用户 | user1 | user123 | 部署和迁移算法 |
| 管理员 | admin1 | admin123 | 用户管理和算法审批 |

## 功能介绍

### 1. 开发者门户 (Developer Portal)

**主要功能：**
- 提交新的加密算法
- 查看提交历史和审批状态
- 测试算法性能
- 管理算法版本

**操作流程：**
1. 使用开发者账户登录
2. 点击"提交算法"
3. 填写算法信息（名称、版本、类型等）
4. 上传安全审计报告
5. 等待管理员审批

### 2. 用户门户 (User Portal)

**主要功能：**
- 部署已批准的算法
- 执行算法迁移
- 管理API密钥
- 监控部署健康状态

**操作流程：**
1. 使用普通用户账户登录
2. 在"算法库"中选择需要的算法
3. 点击"部署"配置部署参数
4. 使用生成的API密钥调用服务

### 3. 管理员门户 (Admin Portal)

**主要功能：**
- 用户账户管理
- 算法审批队列
- 审计日志查看
- 系统配置管理

**超级管理员专属功能（仅中文）：**
- 系统升级
- 备份恢复
- 服务管理
- 维护模式切换

## API使用示例

### 获取API密钥
1. 登录用户门户
2. 部署算法后会自动生成API密钥
3. 在"API密钥管理"页面查看和复制密钥

### API调用示例

```python
import requests

# 设置API密钥
headers = {'X-API-Key': 'your-api-key-here'}

# 生成密钥对
response = requests.post('http://localhost:5001/api/v1/keys/generate', 
                        json={'algorithm_type': 'kyber-1024'},
                        headers=headers)
print(response.json())

# 加密数据
response = requests.post('http://localhost:5001/api/v1/encrypt',
                        json={'data': 'Hello QACMF!'},
                        headers=headers)
print(response.json())

# 执行双签名（区块链）
transaction = {
    'from': '0x1234...',
    'to': '0x5678...',
    'amount': 100
}
response = requests.post('http://localhost:5001/api/v1/protocols/blockchain/dual-sign',
                        json={'transaction': transaction},
                        headers=headers)
print(response.json())
```

## 多语言支持

系统支持12种语言：
- 中文、英语、日语、韩语
- 法语、德语、西班牙语、俄语
- 阿拉伯语、葡萄牙语、意大利语、印地语

切换语言：点击导航栏右上角的语言选择器

## 注意事项

1. **首次使用请修改默认密码**
2. **生产环境部署时需要：**
   - 修改SECRET_KEY
   - 使用PostgreSQL替代SQLite
   - 配置HTTPS
   - 启用防火墙规则
3. **超级管理员功能仅支持中文显示**，这是设计要求
4. **API密钥请妥善保管**，泄露后需要立即重新生成

## 故障排除

### 端口被占用
如果5001端口被占用，可以通过环境变量指定其他端口：
```bash
PORT=8080 python run.py
```

### 数据库错误
删除instance/qacmf.db文件后重新运行即可重建数据库

### 依赖问题
运行以下命令安装所有依赖：
```bash
pip install flask flask-sqlalchemy flask-login flask-babel flask-migrate flask-cors flask-wtf
```

## 开发调试

启动脚本默认开启调试模式，代码修改后会自动重载。

查看日志：
- 控制台输出
- logs/目录下的日志文件

## 联系支持

项目地址：https://github.com/crystal-tensor/QACMF

---

祝您使用愉快！ 