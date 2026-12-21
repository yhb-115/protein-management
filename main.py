def protein_calculation(food,weight):
    if food in food_protein:
        return food_protein[food] * weight / 100
    else:
        return None

def line_process(line):
    line = line.strip().split('\t')
    line[0] = line[0].rstrip(':')
    line[1] = line[1].split(':')
    line[1][1] = line[1][1].rstrip('g')
    line[2] = line[2].split(':')
    line[2][1] = line[2][1].rstrip('g')
    return line

prompt = """
##############蛋白质管理系统##############
#           1.查询食谱                  #
#           2.添加今日饮食               #
#           3.删除今日饮食               #
#           4.退出系统                  #
#######################################
"""


food_protein = {
    # ---- 肉类及禽类 ----
    "牛肉(瘦)": 20.3,        # 协和医院[[1]]
    "猪肉(瘦)": 20.3,        # [[2]]
    "羊肉": 20.5,            # [[3]]
    "鸡胸脯肉": 19.4,        # [[4]]
    "鸡腿": 16.4,            # [[5]]
    "鸡肉": 19.3,            # 《中国食物成分表》[[6]]
    "鸭肉": 11.1,            # [[7]]
    "牛肉干": 45.6,          # [[8]]
    "猪肝": 20.6,            # [[9]]

    # ---- 水产类 ----
    "草鱼": 16.6,            # 《中国食物成分表》[[10]]
    "鲤鱼": 17.0,            # [[11]]
    "鳕鱼": 20.4,            # [[12]]
    "对虾": 20.6,            # [[13]]
    "海虾": 18.7,            # [[14]]
    "草虾": 18.6,            # [[15]]
    "基围虾": 18.2,          # [[16]]
    "墨鱼": 17.0,            # [[17]]
    "干贝": 63.7,            # [[18]]
    "蛤蜊": 15.0,            # [[19]]
    "大黄鱼": 17.7,          # [[20]]
    "黄鳝": 18.0,            # [[21]]
    "鲇鱼": 18.3,            # [[22]]

    # ---- 蛋类 ----
    "鸡蛋": 13.3,            # 《中国食物成分表》[[23]]
    "松花蛋": 14.2,          # [[24]]
    "鹌鹑蛋": 12.8,          # [[25]]

    # ---- 奶类 ----
    "牛奶": 3.0,             # 《中国营养科学全书》[[26]]
    "酸奶": 3.0,             # [[27]](参考牛乳平均值)
    "奶酪(干酪)": 25.7,      # [[28]]
    "全脂奶粉": 24.1,        # [[29]]

    # ---- 豆类及制品 ----
    "黄豆": 35.0,            # 《中国食物成分表》[[30]]
    "绿豆": 21.6,            # 《中国食物成分表》[[31]]
    "豇豆": 35.1,            # [[32]]另有一来源为23.4[[33]]
    "豆腐干": 12.2,          # [[34]]
    "豆腐": 8.1,             # [[35]]
    "豆腐皮": 44.6,          # [[36]]
    "腐竹": 44.6,            # [[37]]

    # ---- 坚果及籽类 ----
    "花生仁": 24.8,          # 《中国食物成分表》[[38]]
    "花生": 21.9,            # [[39]](带壳花生)
    "杏仁": 24.7,            # [[40]]
    "白瓜子": 36.0,          # [[41]]
    "核桃": 14.9,            # [[42]]
    "松子": 14.1,            # [[43]]
    "芝麻": 19.1,            # [[44]]

    # ---- 谷物及淀粉 ----
    "大米(粳米)": 7.3,       # [[45]]
    "籼米": 8.2,             # [[46]]
    "小麦粉": 9.0,           # [[47]]

    # ---- 蔬菜类 ----
    "紫菜(干)": 26.7,        # 《中国食物成分表》[[48]]
    "蘑菇(干)": 21.1,        # 《中国食物成分表》[[49]]
    "大白菜": 1.5,           # 《中国营养科学全书》[[50]]
    "香菇": 2.7,             # [[51]](参考蘑菇数据)

    # ---- 水果类 ----
    "苹果": 0.4,             # [[52]]
}
food_dict = {}
Protein_intake = 0
with open('food.csv','r',encoding='utf-8') as f:
    for line in f:
        line = line_process(line)
        food_dict[line[0]] = {line[1][0]: float(line[1][1]), line[2][0]: float(line[2][1])}  #提前将数据转化为浮点数
        Protein_intake += float(line[2][1])  #摄入的蛋白质

while True:
    print('--------------------------')
    print(f'已食用的食物:')
    for food,data in food_dict.items():
        print(f'{food}: 摄入的质量:{data['摄入的质量']:.2f}g 包含的蛋白质:{data['包含的蛋白质']:.2f}g')
    print(f'当前已摄入的蛋白质:{Protein_intake:.2f}g')
    print(prompt)
    choice = input('请输入要执行的的操作:')
    match choice:

        case "1": #查询食谱
            print(f'{'食物':<12}每100g含蛋白质\n--------------------------')
            for k,v in food_protein.items():
                print(f'{k:<8}{v:>8}g')

        case "2": #添加
            food = input('请输入食物:')
            if food in food_protein:
                try:
                    weight = float(input('请输入摄入的质量(g):'))
                except ValueError:
                    print('请输入数字')
                    continue
                if weight <= 0:
                    print('重量必须大于 0')
                    continue
                Protein_intake += protein_calculation(food,weight)
                if food in food_dict:
                    food_dict[food]['摄入的质量'] += weight
                    food_dict[food]['包含的蛋白质'] += protein_calculation(food,weight)
                else:
                    food_dict[food] = {'摄入的质量':weight,'包含的蛋白质':protein_calculation(food,weight)}
            else:
                print('暂不支持该食物查询')

        case "3": #删除
            food = input('请输入要删除的食物:')
            if food in food_dict:
                Protein_intake -= protein_calculation(food, food_dict[food]['摄入的质量'])
                del food_dict[food]
                print('已删除')
            else:
                print('该食物不存在')

        case "4": #退出
            with open('food.csv','w',encoding='utf-8') as f:
                for k,v in food_dict.items():
                    f.write(k + ':' + '\t')
                    for k1,v1 in v.items():
                        f.write(k1 + ':' + str(v1) + 'g' + '\t')
                    f.write('\n')
            print('已退出')
            break
        case _:
            print('请输入 1~4 的编号')

