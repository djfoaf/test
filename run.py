from app import app, db
from app.models import User, LearnContent, Practice, Exam, DataAnalysisProject

@app.before_first_request
def create_tables():
    db.create_all()
    # 创建默认管理员用户
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        admin = User(username='admin', password='admin123', role='admin')
        db.session.add(admin)
    # 创建默认用户
    user = User.query.filter_by(username='user').first()
    if not user:
        user = User(username='user', password='user123')
        db.session.add(user)
    # 创建示例学习资料
    if LearnContent.query.count() == 0:
        contents = [
            LearnContent(title='Python基础语法', content='变量、数据类型、运算符、控制结构等基础知识', category='基础'),
            LearnContent(title='函数与模块', content='函数定义与调用、模块导入、包管理', category='进阶'),
            LearnContent(title='面向对象编程', content='类与对象、继承、多态、封装', category='进阶'),
            LearnContent(title='文件操作', content='文件读写、异常处理、上下文管理器', category='基础'),
            LearnContent(title='数据结构', content='列表、元组、字典、集合等数据结构的使用', category='基础'),
            LearnContent(title='正则表达式', content='正则表达式语法、模式匹配、替换操作', category='进阶')
        ]
        for content in contents:
            db.session.add(content)
    # 创建示例练习题
    if Practice.query.count() == 0:
        practices = [
            Practice(title='基础练习题1：计算阶乘', content='编写函数计算一个数的阶乘', answer='def factorial(n):\n    if n == 0:\n        return 1\n    else:\n        return n * factorial(n-1)', category='基础'),
            Practice(title='基础练习题2：斐波那契数列', content='生成指定长度的斐波那契数列', answer='def fibonacci(n):\n    fib = [0, 1]\n    for i in range(2, n):\n        fib.append(fib[i-1] + fib[i-2])\n    return fib', category='基础'),
            Practice(title='基础练习题3：质数判断', content='判断一个数是否为质数', answer='def is_prime(n):\n    if n <= 1:\n        return False\n    for i in range(2, int(n**0.5) + 1):\n        if n % i == 0:\n            return False\n    return True', category='基础')
        ]
        for practice in practices:
            db.session.add(practice)
    # 创建示例考试
    if Exam.query.count() == 0:
        exams = [
            Exam(title='Python基础考试', questions='{"questions": [{"type": "multiple_choice", "content": "Python中用来定义函数的关键字是？", "options": ["def", "function", "func", "define"], "answer": "def"}]}', duration=90),
            Exam(title='Python进阶考试', questions='{"questions": [{"type": "multiple_choice", "content": "Python中用来导入模块的关键字是？", "options": ["import", "include", "require", "load"], "answer": "import"}]}', duration=120),
            Exam(title='数据分析专项考试', questions='{"questions": [{"type": "multiple_choice", "content": "Pandas中用来读取CSV文件的函数是？", "options": ["read_csv", "load_csv", "import_csv", "get_csv"], "answer": "read_csv"}]}', duration=150)
        ]
        for exam in exams:
            db.session.add(exam)
    # 创建示例数据分析项目
    if DataAnalysisProject.query.count() == 0:
        projects = [
            DataAnalysisProject(title='项目01：电商订单数据清洗', description='处理缺失值、异常值，格式化时间列，计算总价值', data_file='retail_orders.csv', difficulty='初级'),
            DataAnalysisProject(title='项目02：销售数据分组聚合', description='按产品、地区、时间段分组，计算销售统计指标', data_file='retail_orders.csv', difficulty='初级'),
            DataAnalysisProject(title='项目03：购物篮分析', description='分析商品关联规则，识别热销商品组合', data_file='market_basket.csv', difficulty='中级'),
            DataAnalysisProject(title='项目04：客户聚类分析', description='使用K-means算法对客户进行聚类，识别不同客户群体', data_file='user_logs.csv', difficulty='中级'),
            DataAnalysisProject(title='项目05：销售数据可视化', description='使用matplotlib绘制销售趋势图、分布图等', data_file='retail_orders.csv', difficulty='初级'),
            DataAnalysisProject(title='项目06：A/B测试分析', description='分析不同方案的效果差异，进行显著性检验', data_file='ab_test.csv', difficulty='中级'),
            DataAnalysisProject(title='项目07：时间序列分析', description='分析销售数据的时间趋势，进行单变量预测', data_file='retail_orders.csv', difficulty='高级'),
            DataAnalysisProject(title='项目08：特征工程', description='构建新特征，优化数据结构，为机器学习做准备', data_file='building_data.csv', difficulty='高级'),
            DataAnalysisProject(title='项目09：异常检测', description='使用统计方法和机器学习方法识别异常数据', data_file='retail_orders.csv', difficulty='高级')
        ]
        for project in projects:
            db.session.add(project)
    db.session.commit()

if __name__ == '__main__':
    app.run(debug=True)