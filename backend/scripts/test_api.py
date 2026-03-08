"""
API 测试脚本 - 验证前后端联调

使用方法:
1. 确保后端服务在 http://localhost:8000 运行
2. 运行: python scripts/test_api.py
"""
import requests
import sys

BASE_URL = "http://localhost:8000/api"

# 测试配置
TEST_CREDENTIALS = {
    "username": "admin",
    "password": "admin123"
}

# 全局变量存储 token
token = None


def print_result(test_name, success, message=""):
    """打印测试结果"""
    status = "✓" if success else "✗"
    color = "\033[92m" if success else "\033[91m"
    reset = "\033[0m"
    print(f"{color}{status}{reset} {test_name}", end="")
    if message:
        print(f" - {message}")
    else:
        print()


def test_health():
    """测试健康检查"""
    try:
        response = requests.get(f"{BASE_URL.replace('/api', '')}/health")
        if response.status_code == 200:
            print_result("健康检查", True)
            return True
        else:
            print_result("健康检查", False, f"状态码: {response.status_code}")
            return False
    except Exception as e:
        print_result("健康检查", False, str(e))
        return False


def test_login():
    """测试登录接口"""
    global token
    try:
        response = requests.post(
            f"{BASE_URL}/auth/login",
            data=TEST_CREDENTIALS,
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        if response.status_code == 200:
            data = response.json()
            if "access_token" in data:
                token = data["access_token"]
                print_result("用户登录", True)
                return True
            else:
                print_result("用户登录", False, "响应中没有 access_token")
                return False
        else:
            print_result("用户登录", False, f"状态码: {response.status_code}")
            return False
    except Exception as e:
        print_result("用户登录", False, str(e))
        return False


def test_get_me():
    """测试获取当前用户信息"""
    try:
        response = requests.get(
            f"{BASE_URL}/auth/me",
            headers={"Authorization": f"Bearer {token}"}
        )
        if response.status_code == 200:
            print_result("获取用户信息", True)
            return True
        else:
            print_result("获取用户信息", False, f"状态码: {response.status_code}")
            return False
    except Exception as e:
        print_result("获取用户信息", False, str(e))
        return False


def test_papers_api():
    """测试论文 API"""
    tests_passed = 0
    tests_total = 4

    # 1. 获取所有论文（公开）
    try:
        response = requests.get(f"{BASE_URL}/papers/all")
        if response.status_code == 200:
            print_result("获取所有论文", True)
            tests_passed += 1
        else:
            print_result("获取所有论文", False, f"状态码: {response.status_code}")
    except Exception as e:
        print_result("获取所有论文", False, str(e))

    # 2. 获取论文列表（分页）
    try:
        response = requests.get(f"{BASE_URL}/papers/?skip=0&limit=10")
        if response.status_code == 200:
            data = response.json()
            if data.get("code") == 200:
                print_result("获取论文列表(分页)", True)
                tests_passed += 1
            else:
                print_result("获取论文列表(分页)", False, "响应格式错误")
        else:
            print_result("获取论文列表(分页)", False, f"状态码: {response.status_code}")
    except Exception as e:
        print_result("获取论文列表(分页)", False, str(e))

    # 3. 创建论文（需认证）
    try:
        paper_data = {
            "title": "Test Paper from API Script",
            "authors": ["Test Author"],
            "venue": "Test Venue",
            "year": 2024,
            "abstract": "This is a test paper created by API test script"
        }
        response = requests.post(
            f"{BASE_URL}/papers/",
            json=paper_data,
            headers={"Authorization": f"Bearer {token}"}
        )
        if response.status_code == 201:
            print_result("创建论文", True)
            tests_passed += 1
            created_paper_id = response.json().get("id")

            # 4. 删除刚创建的论文
            if created_paper_id:
                response = requests.delete(
                    f"{BASE_URL}/papers/{created_paper_id}",
                    headers={"Authorization": f"Bearer {token}"}
                )
                if response.status_code == 200:
                    print_result("删除论文", True)
                    tests_passed += 1
                else:
                    print_result("删除论文", False, f"状态码: {response.status_code}")
        else:
            print_result("创建论文", False, f"状态码: {response.status_code}")
    except Exception as e:
        print_result("创建论文", False, str(e))

    return tests_passed, tests_total


def test_projects_api():
    """测试项目 API"""
    tests_passed = 0
    tests_total = 2

    # 1. 获取所有项目
    try:
        response = requests.get(f"{BASE_URL}/projects/all")
        if response.status_code == 200:
            print_result("获取所有项目", True)
            tests_passed += 1
        else:
            print_result("获取所有项目", False, f"状态码: {response.status_code}")
    except Exception as e:
        print_result("获取所有项目", False, str(e))

    # 2. 获取项目列表（分页）
    try:
        response = requests.get(f"{BASE_URL}/projects/?skip=0&limit=10")
        if response.status_code == 200:
            data = response.json()
            if data.get("code") == 200:
                print_result("获取项目列表(分页)", True)
                tests_passed += 1
            else:
                print_result("获取项目列表(分页)", False, "响应格式错误")
        else:
            print_result("获取项目列表(分页)", False, f"状态码: {response.status_code}")
    except Exception as e:
        print_result("获取项目列表(分页)", False, str(e))

    return tests_passed, tests_total


def test_blogs_api():
    """测试博客 API"""
    tests_passed = 0
    tests_total = 3

    # 1. 获取已发布博客
    try:
        response = requests.get(f"{BASE_URL}/blogs/published")
        if response.status_code == 200:
            data = response.json()
            if data.get("code") == 200:
                print_result("获取已发布博客", True)
                tests_passed += 1
            else:
                print_result("获取已发布博客", False, "响应格式错误")
        else:
            print_result("获取已发布博客", False, f"状态码: {response.status_code}")
    except Exception as e:
        print_result("获取已发布博客", False, str(e))

    # 2. 获取所有博客
    try:
        response = requests.get(f"{BASE_URL}/blogs/all")
        if response.status_code == 200:
            print_result("获取所有博客", True)
            tests_passed += 1
        else:
            print_result("获取所有博客", False, f"状态码: {response.status_code}")
    except Exception as e:
        print_result("获取所有博客", False, str(e))

    # 3. 获取博客列表（分页）
    try:
        response = requests.get(f"{BASE_URL}/blogs/?skip=0&limit=10")
        if response.status_code == 200:
            data = response.json()
            if data.get("code") == 200:
                print_result("获取博客列表(分页)", True)
                tests_passed += 1
            else:
                print_result("获取博客列表(分页)", False, "响应格式错误")
        else:
            print_result("获取博客列表(分页)", False, f"状态码: {response.status_code}")
    except Exception as e:
        print_result("获取博客列表(分页)", False, str(e))

    return tests_passed, tests_total


def test_messages_api():
    """测试留言 API"""
    tests_passed = 0
    tests_total = 2

    # 1. 创建留言（公开）
    try:
        message_data = {
            "name": "Test User",
            "email": "test@example.com",
            "content": "This is a test message from API test script"
        }
        response = requests.post(f"{BASE_URL}/messages/", json=message_data)
        if response.status_code == 201:
            print_result("创建留言", True)
            tests_passed += 1
        else:
            print_result("创建留言", False, f"状态码: {response.status_code}")
    except Exception as e:
        print_result("创建留言", False, str(e))

    # 2. 获取留言列表（需认证）
    try:
        response = requests.get(
            f"{BASE_URL}/messages/?skip=0&limit=10",
            headers={"Authorization": f"Bearer {token}"}
        )
        if response.status_code == 200:
            data = response.json()
            if data.get("code") == 200:
                print_result("获取留言列表", True)
                tests_passed += 1
            else:
                print_result("获取留言列表", False, "响应格式错误")
        else:
            print_result("获取留言列表", False, f"状态码: {response.status_code}")
    except Exception as e:
        print_result("获取留言列表", False, str(e))

    return tests_passed, tests_total


def main():
    """主函数"""
    print("=" * 50)
    print("API 测试 - 前后端联调验证")
    print("=" * 50)
    print()

    # 检查服务器是否运行
    print("检查后端服务...")
    if not test_health():
        print()
        print("\033[91m错误: 无法连接到后端服务\033[0m")
        print("请确保后端服务在 http://localhost:8000 运行")
        print("运行命令: python -m uvicorn app.main:app --reload")
        sys.exit(1)

    print()
    print("开始测试 API...")
    print("-" * 50)

    # 测试登录
    if not test_login():
        print()
        print("\033[91m错误: 登录失败，跳过后续测试\033[0m")
        sys.exit(1)

    # 测试获取用户信息
    test_get_me()
    print()

    # 测试论文 API
    print("论文 API 测试:")
    paper_passed, paper_total = test_papers_api()
    print()

    # 测试项目 API
    print("项目 API 测试:")
    project_passed, project_total = test_projects_api()
    print()

    # 测试博客 API
    print("博客 API 测试:")
    blog_passed, blog_total = test_blogs_api()
    print()

    # 测试留言 API
    print("留言 API 测试:")
    message_passed, message_total = test_messages_api()
    print()

    # 统计结果
    total_passed = 1 + paper_passed + project_passed + blog_passed + message_passed
    total_tests = 1 + paper_total + project_total + blog_total + message_total

    print("-" * 50)
    print(f"\n测试结果: {total_passed}/{total_tests} 通过")

    if total_passed == total_tests:
        print("\033[92m✓ 所有测试通过! 前后端联调正常。\033[0m")
        return 0
    else:
        print(f"\033[93m⚠ {total_tests - total_passed} 个测试失败\033[0m")
        return 1


if __name__ == "__main__":
    sys.exit(main())
