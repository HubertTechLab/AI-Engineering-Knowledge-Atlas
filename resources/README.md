# 资源目录

本目录放置**内部资源文件**及其说明，例如自制图表、术语附录、内部整理的数据清单。

## 边界

- 外部资源的**元数据**记录在 `registry/resources.yaml`，不在本目录重复登记。
- 资源与节点的**关联**记录在 `registry/resource_links.yaml`。
- Module / Topic 正文中的资源入口应引用 `KA-R-*`，而不是写死文件路径或链接副本。
- 本目录的文件本身不是分类节点，也不占用 Canonical ID。

## 命名

按用途命名，不使用节点编号作为目录名。例如：

```text
resources/
├── README.md
├── diagrams/           自制示意图（源文件与导出图）
└── glossary/           术语与缩写附录
```

当前阶段尚未加入内部资源文件；资源记录见 `registry/resources.yaml`。