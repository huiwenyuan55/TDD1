# 1. 列表：找出重复的元素
def find_duplicates(lst):
    seen = set()       # 已经见过的元素
    duplicates = set() # 重复出现的元素
    for x in lst:      # 一个一个往下看
        if x in seen:  # 见过它 = 这是第二次遇到 = 重复
            duplicates.add(x)
        else:          # 第一次遇到，先记下来
            seen.add(x)
    return list(duplicates)  # 题目要求返回列表，所以把集合转成列表


# 2. 集合：求差集（只在 a 里、不在 b 里的元素）
def difference_set(a, b):
    return a - b  # 集合自带减法，直接剔除 b 中出现的元素


# 3. 元组：每个元素平方
def square_tuple(tpl):
    # 对每个 x 算 x*x，再用 tuple() 装回元组
    return tuple(x * x for x in tpl)


# 4. 字典：合并两个字典，相同 key 的值相加
def merge_dicts(d1, d2):
    result = d1.copy()             # 复制一份，避免改动原来的 d1
    for k, v in d2.items():        # 遍历 d2 的每个键值对
        # 如果 result 里已有 k，就取它的值加上 v；没有就当 0 再加 v
        result[k] = result.get(k, 0) + v
    return result


# 5. 类：简易待办清单（OOP）
class ToDo:
    def __init__(self):
        self.tasks = []  # 用一个列表存放任务

    def add_task(self, task):
        self.tasks.append(task)  # 加一个任务

    def remove_task(self, task):
        if task in self.tasks:   # 先确认任务存在，不然 remove 会报错
            self.tasks.remove(task)

    def list_tasks(self):
        return self.tasks[:]     # 返回副本，防止外部改到内部数据


# 6. 函数：展开一层嵌套列表
def flatten_list_once(lst):
    result = []
    for x in lst:
        if isinstance(x, list):  # 如果 x 本身是列表 → 把里面的摊开加进来
            result.extend(x)
        else:                    # 否则就是普通元素 → 直接加
            result.append(x)
    return result
