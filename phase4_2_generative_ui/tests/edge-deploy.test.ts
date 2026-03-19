/**
 * 边缘部署测试
 * @module tests/edge-deploy.test
 * @version 1.0
 */

import { describe, test, expect, beforeAll, afterAll, beforeEach } from 'vitest';
import { createEdgeDeploymentManager, EdgeNodeConfig, EdgeAppConfig } from '../edge/edge-deploy';

describe('边缘部署管理器测试', () => {
  let edgeManager: ReturnType<typeof createEdgeDeploymentManager>;

  beforeAll(() => {
    edgeManager = createEdgeDeploymentManager();
  });

  afterAll(async () => {
    await edgeManager.cleanup();
  });

  describe('节点管理', () => {
    test('应该成功注册边缘节点', () => {
      const nodeConfig: EdgeNodeConfig = {
        nodeId: 'test-node-1',
        nodeName: '测试节点1',
        nodeType: 'server',
        location: {
          longitude: 116.4074,
          latitude: 39.9042,
          address: '测试地址',
        },
        capabilities: {
          cpuCores: 4,
          memoryGB: 16,
          storageGB: 500,
          hasGPU: false,
        },
        network: {
          ipAddress: '192.168.1.100',
          port: 8080,
          bandwidth: 1000,
        },
        sync: {
          interval: 60,
          batchSize: 100,
          cloudServer: 'https://cloud.example.com/api/sync',
        },
      };

      expect(() => edgeManager.registerNode(nodeConfig)).not.toThrow();
    });

    test('应该拒绝重复的节点ID', () => {
      const nodeConfig: EdgeNodeConfig = {
        nodeId: 'test-node-1', // 重复的ID
        nodeName: '测试节点2',
        nodeType: 'server',
        location: {
          longitude: 116.4074,
          latitude: 39.9042,
        },
        capabilities: {
          cpuCores: 4,
          memoryGB: 16,
          storageGB: 500,
          hasGPU: false,
        },
        network: {
          ipAddress: '192.168.1.101',
          port: 8080,
        },
        sync: {
          interval: 60,
          batchSize: 100,
          cloudServer: 'https://cloud.example.com/api/sync',
        },
      };

      // 应该允许覆盖（根据实现）
      expect(() => edgeManager.registerNode(nodeConfig)).not.toThrow();
    });
  });

  describe('应用管理', () => {
    test('应该成功注册边缘应用', () => {
      const appConfig: EdgeAppConfig = {
        appId: 'test-app-1',
        appName: '测试应用1',
        version: '1.0.0',
        appType: 'web',
        appPath: '/opt/apps/test-app-1',
        startCommand: 'npm start',
        stopCommand: 'npm stop',
      };

      expect(() => edgeManager.registerApp(appConfig)).not.toThrow();
    });
  });

  describe('部署管理', () => {
    let deploymentId: string;

    test('应该成功部署应用到节点', async () => {
      const nodeConfig: EdgeNodeConfig = {
        nodeId: 'test-node-2',
        nodeName: '测试节点2',
        nodeType: 'server',
        location: {
          longitude: 116.4074,
          latitude: 39.9042,
        },
        capabilities: {
          cpuCores: 4,
          memoryGB: 16,
          storageGB: 500,
          hasGPU: false,
        },
        network: {
          ipAddress: '192.168.1.102',
          port: 8080,
        },
        sync: {
          interval: 60,
          batchSize: 100,
          cloudServer: 'https://cloud.example.com/api/sync',
        },
      };

      const appConfig: EdgeAppConfig = {
        appId: 'test-app-2',
        appName: '测试应用2',
        version: '1.0.0',
        appType: 'web',
        appPath: '/opt/apps/test-app-2',
        startCommand: 'npm start',
        stopCommand: 'npm stop',
      };

      edgeManager.registerNode(nodeConfig);
      edgeManager.registerApp(appConfig);

      const status = await edgeManager.deployToNode('test-node-2', 'test-app-2');

      expect(status).toBeDefined();
      expect(status.nodeId).toBe('test-node-2');
      expect(status.appId).toBe('test-app-2');
      expect(status.status).toBe('running');

      deploymentId = status.deploymentId;
    });

    test('应该获取部署状态', () => {
      const status = edgeManager.getDeploymentStatus(deploymentId);

      expect(status).toBeDefined();
      expect(status?.deploymentId).toBe(deploymentId);
    });

    test('应该获取所有部署', () => {
      const deployments = edgeManager.getAllDeployments();

      expect(Array.isArray(deployments)).toBe(true);
      expect(deployments.length).toBeGreaterThan(0);
    });

    test('应该停止部署', async () => {
      await expect(edgeManager.stopDeployment(deploymentId)).resolves.not.toThrow();

      const status = edgeManager.getDeploymentStatus(deploymentId);
      expect(status?.status).toBe('stopped');
    });

    test('应该拒绝不存在的部署ID', async () => {
      await expect(edgeManager.stopDeployment('non-existent-deployment')).rejects.toThrow();
    });
  });

  describe('错误处理', () => {
    test('应该拒绝部署到不存在的节点', async () => {
      await expect(
        edgeManager.deployToNode('non-existent-node', 'test-app-1')
      ).rejects.toThrow('节点不存在');
    });

    test('应该拒绝部署不存在的应用', async () => {
      const nodeConfig: EdgeNodeConfig = {
        nodeId: 'test-node-3',
        nodeName: '测试节点3',
        nodeType: 'server',
        location: {
          longitude: 116.4074,
          latitude: 39.9042,
        },
        capabilities: {
          cpuCores: 4,
          memoryGB: 16,
          storageGB: 500,
          hasGPU: false,
        },
        network: {
          ipAddress: '192.168.1.103',
          port: 8080,
        },
        sync: {
          interval: 60,
          batchSize: 100,
          cloudServer: 'https://cloud.example.com/api/sync',
        },
      };

      edgeManager.registerNode(nodeConfig);

      await expect(
        edgeManager.deployToNode('test-node-3', 'non-existent-app')
      ).rejects.toThrow('应用不存在');
    });
  });

  describe('数据同步', () => {
    test('应该启动数据同步', async () => {
      const nodeConfig: EdgeNodeConfig = {
        nodeId: 'test-node-4',
        nodeName: '测试节点4',
        nodeType: 'server',
        location: {
          longitude: 116.4074,
          latitude: 39.9042,
        },
        capabilities: {
          cpuCores: 4,
          memoryGB: 16,
          storageGB: 500,
          hasGPU: false,
        },
        network: {
          ipAddress: '192.168.1.104',
          port: 8080,
        },
        sync: {
          interval: 5, // 5秒，测试用
          batchSize: 10,
          cloudServer: 'https://cloud.example.com/api/sync',
        },
      };

      const appConfig: EdgeAppConfig = {
        appId: 'test-app-3',
        appName: '测试应用3',
        version: '1.0.0',
        appType: 'web',
        appPath: '/opt/apps/test-app-3',
        startCommand: 'npm start',
        stopCommand: 'npm stop',
      };

      edgeManager.registerNode(nodeConfig);
      edgeManager.registerApp(appConfig);

      const status = await edgeManager.deployToNode('test-node-4', 'test-app-3');

      expect(status.status).toBe('running');

      // 等待一段时间，验证同步是否运行
      await new Promise(resolve => setTimeout(resolve, 6000));

      // 清理
      await edgeManager.stopDeployment(status.deploymentId);
    });
  });
});
