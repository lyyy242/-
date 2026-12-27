# Todo CLI

一个使用 Python 开发的命令行待办事项管理器。

![Tests](https://github.com/lyyy242/-/actions/workflows/ci.yml/badge.svg)
## 功能

- 添加任务
- 查看任务
- 完成任务
- 删除任务
- JSON 本地存储

## 运行方法

python todo.py add "学习Python"

python todo.py list

python todo.py done 1

python todo.py delete 1

## 测试

python -m unittest -v

## Continuous Integration

GitHub Actions automatically runs unit tests
on push and pull requests.