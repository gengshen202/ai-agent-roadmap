

|词|意思|在哪见过|
|-|-|-|
|figure|画布（一张空白纸）|chart.py|
|bins|分组的箱子数|hist|
|xlabel / ylabel|横轴标签 / 纵轴标签|chart.py|
|split|切开（strip 是削边）|类型拆词|
|counter\[t] += 1|这个类型记一票|类型统计|
|savefig|保存 + 图|chart.py|

pandas	数据分析库，名字来自“panel data”

pd	pandas 的通用缩写别名

DataFrame	数据框 = 内存里的一张表格

read\_csv	读取 CSV 文件

head()	看前几行（默认 5 行）

df	DataFrame 的约定俗成变量名

sort\_values	按某一列排序

ascending	升序（True 小到大，False 大到小）

head(10)	取前 10 行

df\["年代"]	取出“年代”这一列

.astype(str)	把这一列全转成字符串

.str\[:4]	每个字符串取前 4 个字符（"1961(中国大陆)" → "1961"）

.astype(int)	再全转成整数

=	把结果存回 df 的“年代”列（覆盖原值）

//	整除（只要商，不要余数），1994 // 10 = 199

\* 10	乘回去，199 \* 10 = 1990

df\["年代"] // 10 \* 10	把每一年归到它所在的十年（1994 → 1990）

df\["十年代"] = ...	结果存成新列“十年代”

.str.split(" ")	把每格的字符串按空格切开，变成列表

.explode("类型")	把列表“炸开”：一个含 2 个类型的格子，变成 2 行

.value\_counts()	数每个值出现了几次（等于 Counter）

read\_csv	读表	25 行（csv.DictReader + 循环）

shape / head	看规模、看前几行	5 行

sort\_values	排序	20 行（冒泡/记录分数）

groupby + mean()	分组求平均	30 行（字典累加）

explode + value\_counts	拆开统计	10 行（Counter）

FastAPI()	创建一个“应用”对象，名字叫 app（你起的）

@app.get("/")	装饰器。念作“当有人用 GET 方法访问 / 这个地址时，执行下面这个函数”。/ 是网站首页

return {"message": "hello"}	返回一个字典，FastAPI 会自动把它变成 JSON 发回浏览器

uvicorn	启动服务器的命令

\--reload	改了代码自动重启（开发时用，免得每次手动关开）

templates = Jinja2Templates(directory="templates")	告诉 FastAPI：模板在 templates 文件夹里

request: Request	浏览器发来的请求对象，模板渲染要用它

TemplateResponse(...)	把模板和数据合起来，生成 HTML 发回去

csv.DictReader	你用过：读 CSV 每行变成字典

"/movie/{rank}"	网址里 {rank} 是占位符，会变。访问 /movie/1 时 rank = "1"

def detail(request: Request, rank: str)	函数多收一个参数，名字必须和 {rank} 一模一样

"排名"] == rank	排名列是字符串，rank 也是字符串，能直接比

break	找到就停，不用再看后面的

StaticFiles	FastAPI 提供的“静态文件服务器”

app.mount("/static", ...)	把网址 /static/... 交给这个文件服务器

directory="static"	去 static 文件夹里找文件

