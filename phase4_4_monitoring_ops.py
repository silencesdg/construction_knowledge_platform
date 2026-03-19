# Phase 4.4 - 监控运维系统
# 目标: 实现性能监控、错误监控、运维工具
# 作者: 三德子 🐈
# 日期: 2026-03-16

import os
import json
import time
import psutil
import asyncio
import aiohttp
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from enum import Enum
import logging
from pathlib import Path
import traceback
from collections import defaultdict
import smtplib
from email.mime.text import MIMEText

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class AlertLevel(Enum):
    """告警级别"""
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"


@dataclass
class MetricData:
    """监控指标数据"""
    name: str
    value: float
    unit: str
    timestamp: datetime
    tags: Dict[str, str] = field(default_factory=dict)


@dataclass
class AlertData:
    """告警数据"""
    level: AlertLevel
    message: str
    service: str
    timestamp: datetime
    details: Dict[str, Any] = field(default_factory=dict)


class PerformanceMonitor:
    """性能监控器"""
    
    def __init__(self):
        self.metrics: List[MetricData] = []
        self.thresholds = {
            'cpu_percent': 80.0,
            'memory_percent': 85.0,
            'disk_percent': 90.0,
            'response_time': 2.0,
            'error_rate': 5.0
        }
    
    def collect_system_metrics(self) -> Dict[str, float]:
        """收集系统指标"""
        metrics = {
            'cpu_percent': psutil.cpu_percent(interval=1),
            'memory_percent': psutil.virtual_memory().percent,
            'disk_percent': psutil.disk_usage('/').percent,
            'memory_used_gb': psutil.virtual_memory().used / (1024**3),
            'disk_used_gb': psutil.disk_usage('/').used / (1024**3),
            'network_sent_mb': psutil.net_io_counters().bytes_sent / (1024**2),
            'network_recv_mb': psutil.net_io_counters().bytes_recv / (1024**2)
        }
        return metrics
    
    def collect_api_metrics(self, response_times: List[float]) -> Dict[str, float]:
        """收集API指标"""
        if not response_times:
            return {}
        
        metrics = {
            'avg_response_time': sum(response_times) / len(response_times),
            'min_response_time': min(response_times),
            'max_response_time': max(response_times),
            'p95_response_time': sorted(response_times)[int(len(response_times) * 0.95)] if len(response_times) >= 20 else max(response_times),
            'p99_response_time': sorted(response_times)[int(len(response_times) * 0.99)] if len(response_times) >= 100 else max(response_times),
            'request_count': len(response_times)
        }
        return metrics
    
    def check_thresholds(self, metrics: Dict[str, float]) -> List[AlertData]:
        """检查阈值并生成告警"""
        alerts = []
        
        for metric_name, value in metrics.items():
            threshold = self.thresholds.get(metric_name)
            if threshold and value > threshold:
                level = AlertLevel.CRITICAL if value > threshold * 1.2 else AlertLevel.WARNING
                alerts.append(AlertData(
                    level=level,
                    message=f"{metric_name} exceeds threshold: {value:.2f} > {threshold:.2f}",
                    service="system",
                    timestamp=datetime.utcnow(),
                    details={'metric': metric_name, 'value': value, 'threshold': threshold}
                ))
        
        return alerts


class ErrorMonitor:
    """错误监控器"""
    
    def __init__(self):
        self.error_counts: Dict[str, int] = defaultdict(int)
        self.error_history: List[Dict] = []
        self.max_history = 1000
    
    def record_error(self, error: Exception, context: Dict = None):
        """记录错误"""
        error_type = type(error).__name__
        self.error_counts[error_type] += 1
        
        error_data = {
            'timestamp': datetime.utcnow().isoformat(),
            'error_type': error_type,
            'error_message': str(error),
            'traceback': traceback.format_exc(),
            'context': context or {}
        }
        
        self.error_history.append(error_data)
        
        # 限制历史记录数量
        if len(self.error_history) > self.max_history:
            self.error_history = self.error_history[-self.max_history:]
        
        logger.error(f"Error recorded: {error_type} - {str(error)}")
    
    def get_error_stats(self) -> Dict[str, Any]:
        """获取错误统计"""
        return {
            'total_errors': sum(self.error_counts.values()),
            'error_types': dict(self.error_counts),
            'recent_errors': self.error_history[-10:],
            'top_errors': sorted(self.error_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        }
    
    def get_error_trend(self, hours: int = 24) -> Dict[str, List]:
        """获取错误趋势"""
        cutoff = datetime.utcnow() - timedelta(hours=hours)
        
        timeline = defaultdict(int)
        for error in self.error_history:
            error_time = datetime.fromisoformat(error['timestamp'])
            if error_time >= cutoff:
                hour_key = error_time.strftime('%Y-%m-%d %H:00')
                timeline[hour_key] += 1
        
        return {
            'timeline': dict(sorted(timeline.items())),
            'total': sum(timeline.values())
        }


class LogMonitor:
    """日志监控器"""
    
    def __init__(self, log_file: str):
        self.log_file = Path(log_file)
        self.last_position = 0
        self.log_patterns = {
            'ERROR': 'error',
            'CRITICAL': 'critical',
            'Exception': 'error',
            'Failed': 'error',
            'WARNING': 'warning'
        }
    
    def watch_logs(self, callback):
        """监控日志文件"""
        if not self.log_file.exists():
            logger.warning(f"Log file not found: {self.log_file}")
            return
        
        with open(self.log_file, 'r') as f:
            f.seek(self.last_position)
            
            while True:
                line = f.readline()
                if not line:
                    time.sleep(0.1)
                    continue
                
                self.last_position = f.tell()
                
                # 检查日志模式
                for pattern, level in self.log_patterns.items():
                    if pattern in line:
                        callback(line, level)
                        break


class HealthChecker:
    """健康检查器"""
    
    def __init__(self):
        self.checks = {
            'api': self._check_api,
            'database': self._check_database,
            'redis': self._check_redis,
            'llm_service': self._check_llm_service
        }
        self.health_status = {}
    
    async def _check_api(self) -> Dict[str, bool]:
        """检查API服务"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get('http://localhost:8000/health') as response:
                    return {'api': response.status == 200}
        except Exception as e:
            logger.error(f"API health check failed: {e}")
            return {'api': False}
    
    async def _check_database(self) -> Dict[str, bool]:
        """检查数据库连接"""
        # TODO: 实现数据库连接检查
        return {'database': True}
    
    async def _check_redis(self) -> Dict[str, bool]:
        """检查Redis连接"""
        try:
            import redis
            r = redis.Redis(host='localhost', port=6379, db=0)
            r.ping()
            return {'redis': True}
        except Exception as e:
            logger.error(f"Redis health check failed: {e}")
            return {'redis': False}
    
    async def _check_llm_service(self) -> Dict[str, bool]:
        """检查LLM服务"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get('http://localhost:9000/api/health') as response:
                    return {'llm_service': response.status == 200}
        except Exception as e:
            logger.error(f"LLM service health check failed: {e}")
            return {'llm_service': False}
    
    async def run_all_checks(self) -> Dict[str, Any]:
        """运行所有健康检查"""
        results = {}
        for name, check_func in self.checks.items():
            result = await check_func()
            results.update(result)
        
        self.health_status = {
            'timestamp': datetime.utcnow().isoformat(),
            'status': 'healthy' if all(results.values()) else 'unhealthy',
            'checks': results
        }
        
        return self.health_status


class AlertManager:
    """告警管理器"""
    
    def __init__(self):
        self.alerts: List[AlertData] = []
        self.alert_history: List[AlertData] = []
        self.notification_channels = []
    
    def add_alert(self, alert: AlertData):
        """添加告警"""
        self.alerts.append(alert)
        self.alert_history.append(alert)
        
        logger.warning(f"Alert: {alert.level.value} - {alert.message}")
        
        # 发送通知
        self._send_notification(alert)
    
    def _send_notification(self, alert: AlertData):
        """发送告警通知"""
        # TODO: 实现邮件、钉钉、企业微信等通知渠道
        pass
    
    def get_active_alerts(self) -> List[AlertData]:
        """获取活跃告警"""
        return self.alerts
    
    def clear_alerts(self):
        """清除已解决的告警"""
        self.alerts.clear()


class MetricsCollector:
    """指标收集器"""
    
    def __init__(self):
        self.performance_monitor = PerformanceMonitor()
        self.error_monitor = ErrorMonitor()
        self.health_checker = HealthChecker()
        self.alert_manager = AlertManager()
    
    async def collect_all_metrics(self) -> Dict[str, Any]:
        """收集所有指标"""
        # 收集系统指标
        system_metrics = self.performance_monitor.collect_system_metrics()
        
        # 检查阈值
        alerts = self.performance_monitor.check_thresholds(system_metrics)
        for alert in alerts:
            self.alert_manager.add_alert(alert)
        
        # 运行健康检查
        health_status = await self.health_checker.run_all_checks()
        
        return {
            'timestamp': datetime.utcnow().isoformat(),
            'system_metrics': system_metrics,
            'error_stats': self.error_monitor.get_error_stats(),
            'health_status': health_status,
            'active_alerts': len(self.alert_manager.get_active_alerts())
        }


class OpsTools:
    """运维工具"""
    
    @staticmethod
    def restart_service(service_name: str) -> bool:
        """重启服务"""
        try:
            import subprocess
            subprocess.run(['systemctl', 'restart', service_name], check=True)
            logger.info(f"Service {service_name} restarted successfully")
            return True
        except Exception as e:
            logger.error(f"Failed to restart service {service_name}: {e}")
            return False
    
    @staticmethod
    def clear_cache() -> bool:
        """清理缓存"""
        try:
            # 清理Python缓存
            import subprocess
            subprocess.run(['find', '.', '-type', 'd', '-name', '__pycache__', '-exec', 'rm', '-rf', '{}', '+'], shell=True)
            logger.info("Cache cleared successfully")
            return True
        except Exception as e:
            logger.error(f"Failed to clear cache: {e}")
            return False
    
    @staticmethod
    def get_service_status() -> Dict[str, str]:
        """获取服务状态"""
        services = ['api', 'llm', 'redis', 'neo4j']
        status = {}
        
        for service in services:
            try:
                import subprocess
                result = subprocess.run(['systemctl', 'is-active', service], capture_output=True, text=True)
                status[service] = result.stdout.strip()
            except Exception as e:
                status[service] = f"unknown: {e}"
        
        return status


# 监控仪表盘
class MonitoringDashboard:
    """监控仪表盘"""
    
    def __init__(self, collector: MetricsCollector):
        self.collector = collector
    
    def generate_dashboard(self) -> Dict[str, Any]:
        """生成监控仪表盘数据"""
        metrics = asyncio.run(self.collector.collect_all_metrics())
        
        dashboard = {
            'summary': {
                'status': metrics['health_status']['status'],
                'active_alerts': metrics['active_alerts'],
                'total_errors': metrics['error_stats']['total_errors'],
                'cpu_usage': metrics['system_metrics']['cpu_percent'],
                'memory_usage': metrics['system_metrics']['memory_percent']
            },
            'system_metrics': metrics['system_metrics'],
            'error_stats': metrics['error_stats'],
            'health_checks': metrics['health_status']['checks']
        }
        
        return dashboard


# 示例使用
async def main():
    print("=== Phase 4.4 - 监控运维系统测试 ===")
    
    # 创建指标收集器
    collector = MetricsCollector()
    
    # 收集指标
    metrics = await collector.collect_all_metrics()
    print(f"✅ Metrics collected: {json.dumps(metrics, indent=2, ensure_ascii=False)}")
    
    # 创建仪表盘
    dashboard = MonitoringDashboard(collector)
    dashboard_data = dashboard.generate_dashboard()
    print(f"✅ Dashboard generated: {json.dumps(dashboard, indent=2, ensure_ascii=False)}")
    
    # 测试运维工具
    ops = OpsTools()
    service_status = ops.get_service_status()
    print(f"✅ Service status: {json.dumps(service_status, indent=2, ensure_ascii=False)}")
    
    print("\n=== 监控运维系统测试完成 ✅ ===")


if __name__ == "__main__":
    asyncio.run(main())
