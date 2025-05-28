"""
系统管理器模块
提供系统状态监控、备份恢复、服务管理等功能
"""

import os
import platform
import psutil
import datetime
import json
import shutil
import subprocess
from pathlib import Path
import tarfile
import logging
import socket

logger = logging.getLogger(__name__)


class SystemManager:
    """系统管理器类"""
    
    def __init__(self):
        self.backup_dir = Path("backups")
        self.backup_dir.mkdir(exist_ok=True)
        self.log_dir = Path("logs")
        self.log_dir.mkdir(exist_ok=True)
    
    def get_system_info(self):
        """获取系统信息"""
        return {
            'qacmf_version': '2.0.0',
            'platform': platform.system(),
            'platform_release': platform.release(),
            'platform_version': platform.version(),
            'architecture': platform.machine(),
            'hostname': platform.node(),
            'python_version': platform.python_version(),
            'cpu_count': psutil.cpu_count(),
            'memory_total': psutil.virtual_memory().total,
            'disk_total': psutil.disk_usage('/').total
        }
    
    def get_system_status(self):
        """获取系统状态"""
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        # 计算运行时间
        boot_time = datetime.datetime.fromtimestamp(psutil.boot_time())
        uptime = datetime.datetime.now() - boot_time
        
        return {
            'cpu_usage': cpu_percent,
            'memory_usage': memory.percent,
            'memory_available': memory.available,
            'disk_usage': disk.percent,
            'disk_free': disk.free,
            'uptime': str(uptime).split('.')[0],
            'status': self._determine_health_status(cpu_percent, memory.percent, disk.percent)
        }
    
    def _determine_health_status(self, cpu, memory, disk):
        """判断系统健康状态"""
        if cpu > 90 or memory > 90 or disk > 90:
            return 'critical'
        elif cpu > 70 or memory > 70 or disk > 80:
            return 'warning'
        else:
            return 'healthy'
    
    def create_backup(self):
        """创建系统备份"""
        timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_name = f"qacmf_backup_{timestamp}.tar.gz"
        backup_path = self.backup_dir / backup_name
        
        try:
            with tarfile.open(backup_path, 'w:gz') as tar:
                # 备份数据库
                if Path('instance/qacmf.db').exists():
                    tar.add('instance/qacmf.db', arcname='database/qacmf.db')
                
                # 备份配置文件
                if Path('config').exists():
                    tar.add('config', arcname='config')
                
                # 备份上传的文件
                if Path('uploads').exists():
                    tar.add('uploads', arcname='uploads')
            
            logger.info(f"Backup created: {backup_name}")
            return backup_name
        except Exception as e:
            logger.error(f"Backup failed: {str(e)}")
            raise
    
    def restore_backup(self, backup_file):
        """恢复系统备份"""
        backup_path = self.backup_dir / backup_file
        
        if not backup_path.exists():
            raise FileNotFoundError(f"Backup file not found: {backup_file}")
        
        try:
            # 创建临时恢复目录
            restore_dir = Path('restore_temp')
            restore_dir.mkdir(exist_ok=True)
            
            with tarfile.open(backup_path, 'r:gz') as tar:
                tar.extractall(restore_dir)
            
            # 恢复数据库
            if (restore_dir / 'database/qacmf.db').exists():
                shutil.copy2(restore_dir / 'database/qacmf.db', 'instance/qacmf.db')
            
            # 恢复配置
            if (restore_dir / 'config').exists():
                shutil.rmtree('config', ignore_errors=True)
                shutil.copytree(restore_dir / 'config', 'config')
            
            # 恢复上传文件
            if (restore_dir / 'uploads').exists():
                shutil.rmtree('uploads', ignore_errors=True)
                shutil.copytree(restore_dir / 'uploads', 'uploads')
            
            # 清理临时目录
            shutil.rmtree(restore_dir)
            
            logger.info(f"Backup restored: {backup_file}")
        except Exception as e:
            logger.error(f"Restore failed: {str(e)}")
            raise
    
    def get_services_status(self):
        """获取服务状态"""
        services = []
        
        # 检查Flask应用
        services.append({
            'name': 'qacmf-web',
            'display_name': 'QACMF Web服务',
            'status': 'running' if self._check_port(5001) else 'stopped',
            'port': 5001
        })
        
        # 检查数据库
        services.append({
            'name': 'database',
            'display_name': '数据库服务',
            'status': 'running' if Path('instance/qacmf.db').exists() else 'stopped',
            'type': 'SQLite'
        })
        
        return services
    
    def _check_port(self, port):
        """检查端口是否被占用"""
        try:
            # 在macOS上，psutil.net_connections()可能需要特殊权限
            # 使用更安全的方法检查端口
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex(('localhost', port))
            sock.close()
            return result == 0
        except Exception:
            # 如果检查失败，假设端口未被占用
            return False
    
    def manage_service(self, service_name, action):
        """管理服务"""
        # 这里是模拟的服务管理，实际应用中需要根据具体服务实现
        if service_name == 'qacmf-web':
            if action == 'restart':
                # 重启Flask应用的逻辑
                return {'status': 'success', 'message': '服务重启成功'}
        
        return {'status': 'success', 'message': f'{service_name} {action} 完成'}
    
    def run_diagnostics(self):
        """运行系统诊断"""
        diagnostics = {
            'timestamp': datetime.datetime.now().isoformat(),
            'checks': []
        }
        
        # 检查磁盘空间
        try:
            disk = psutil.disk_usage('/')
            status = 'pass' if disk.percent < 80 else ('warning' if disk.percent < 90 else 'fail')
            diagnostics['checks'].append({
                'name': '磁盘空间',
                'status': status,
                'details': f'使用率: {disk.percent:.1f}% ({disk.free // (1024**3):.1f}GB 可用)'
            })
        except Exception as e:
            diagnostics['checks'].append({
                'name': '磁盘空间',
                'status': 'fail',
                'details': f'检查失败: {str(e)}'
            })
        
        # 检查内存
        try:
            memory = psutil.virtual_memory()
            status = 'pass' if memory.percent < 80 else ('warning' if memory.percent < 90 else 'fail')
            diagnostics['checks'].append({
                'name': '内存使用',
                'status': status,
                'details': f'使用率: {memory.percent:.1f}% ({memory.available // (1024**3):.1f}GB 可用)'
            })
        except Exception as e:
            diagnostics['checks'].append({
                'name': '内存使用',
                'status': 'fail',
                'details': f'检查失败: {str(e)}'
            })
        
        # 检查CPU使用率
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            status = 'pass' if cpu_percent < 70 else ('warning' if cpu_percent < 90 else 'fail')
            diagnostics['checks'].append({
                'name': 'CPU使用率',
                'status': status,
                'details': f'当前使用率: {cpu_percent:.1f}%'
            })
        except Exception as e:
            diagnostics['checks'].append({
                'name': 'CPU使用率',
                'status': 'fail',
                'details': f'检查失败: {str(e)}'
            })
        
        # 检查数据库
        db_exists = Path('instance/qacmf.db').exists()
        if db_exists:
            try:
                db_size = Path('instance/qacmf.db').stat().st_size
                diagnostics['checks'].append({
                    'name': '数据库连接',
                    'status': 'pass',
                    'details': f'数据库文件存在，大小: {db_size // 1024:.1f}KB'
                })
            except Exception as e:
                diagnostics['checks'].append({
                    'name': '数据库连接',
                    'status': 'warning',
                    'details': f'数据库文件存在但无法读取大小: {str(e)}'
                })
        else:
            diagnostics['checks'].append({
                'name': '数据库连接',
                'status': 'fail',
                'details': '数据库文件不存在'
            })
        
        # 检查Web服务端口
        try:
            web_running = self._check_port(5001)
            diagnostics['checks'].append({
                'name': 'Web服务',
                'status': 'pass' if web_running else 'fail',
                'details': f'端口5001 {"正在监听" if web_running else "未监听"}'
            })
        except Exception as e:
            diagnostics['checks'].append({
                'name': 'Web服务',
                'status': 'fail',
                'details': f'检查失败: {str(e)}'
            })
        
        # 检查备份
        try:
            backups = list(self.backup_dir.glob('*.tar.gz'))
            if backups:
                # 获取最新备份的时间
                latest_backup = max(backups, key=lambda x: x.stat().st_mtime)
                backup_time = datetime.datetime.fromtimestamp(latest_backup.stat().st_mtime)
                days_old = (datetime.datetime.now() - backup_time).days
                
                if days_old <= 7:
                    status = 'pass'
                    details = f'找到 {len(backups)} 个备份文件，最新备份: {days_old}天前'
                elif days_old <= 30:
                    status = 'warning'
                    details = f'找到 {len(backups)} 个备份文件，最新备份: {days_old}天前 (建议更新)'
                else:
                    status = 'fail'
                    details = f'找到 {len(backups)} 个备份文件，最新备份: {days_old}天前 (过期)'
            else:
                status = 'warning'
                details = '未找到备份文件，建议创建备份'
                
            diagnostics['checks'].append({
                'name': '备份状态',
                'status': status,
                'details': details
            })
        except Exception as e:
            diagnostics['checks'].append({
                'name': '备份状态',
                'status': 'fail',
                'details': f'检查失败: {str(e)}'
            })
        
        # 检查系统负载（仅Unix系统）
        try:
            if hasattr(os, 'getloadavg'):
                load_avg = os.getloadavg()
                cpu_count = psutil.cpu_count()
                load_percent = (load_avg[0] / cpu_count) * 100
                
                status = 'pass' if load_percent < 70 else ('warning' if load_percent < 100 else 'fail')
                diagnostics['checks'].append({
                    'name': '系统负载',
                    'status': status,
                    'details': f'1分钟平均负载: {load_avg[0]:.2f} ({load_percent:.1f}%)'
                })
        except Exception:
            # Windows系统或其他不支持getloadavg的系统
            pass
        
        return diagnostics
    
    def get_system_logs(self, log_type, lines=100):
        """获取系统日志"""
        log_files = {
            'application': self.log_dir / 'app.log',
            'error': self.log_dir / 'error.log',
            'access': self.log_dir / 'access.log',
            'security': self.log_dir / 'security.log'
        }
        
        log_file = log_files.get(log_type)
        if not log_file or not log_file.exists():
            return []
        
        # 读取最后N行
        with open(log_file, 'r', encoding='utf-8') as f:
            lines_list = f.readlines()
            return lines_list[-lines:]
    
    def check_available_upgrades(self):
        """检查可用的升级"""
        # 模拟检查升级
        return [
            {
                'version': '2.1.0',
                'release_date': '2024-02-01',
                'features': ['增强的量子算法支持', '性能优化'],
                'download_url': 'https://github.com/crystal-tensor/QACMF/releases/v2.1.0'
            }
        ]
    
    def perform_upgrade(self, upgrade_file):
        """执行系统升级"""
        # 这里是模拟的升级过程
        # 实际应用中需要实现完整的升级逻辑
        logger.info(f"Performing upgrade with file: {upgrade_file}")
        return {'status': 'success', 'version': '2.1.0'}


# 创建全局实例
system_manager = SystemManager() 