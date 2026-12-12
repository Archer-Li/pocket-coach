# 数据格式 v1

Google Sheets 用下列五个固定英文页签。第 1 行是表头。记录日期按 Settings 的 IANA 时区保存为 YYYY-MM-DD 文本，时间为 HH:mm 文本。更新时间使用带时区的 ISO 8601。所有营养、体重和活动数值使用表头标明的单位，展示时可换算。空值表示未知，数值 0 表示已记录为零。百分比字段用百分点，22 表示 22%。

## 列顺序与类型

| 页签 | 列顺序 |
| --- | --- |
| Settings | `key` 文本，`value` 按配置类型，`unit` 文本，`updated_at` 时间戳 |
| Food Log | `record_id` 文本，`local_date` 日期，`local_time` 时间，`meal` 文本，`food` 文本，`portion` 文本，`kcal`、`kcal_low`、`kcal_high` 热量数值，`protein_g`、`carbs_g`、`fat_g`、`fiber_g` 克数，`source`、`confidence`、`notes` 文本 |
| Body Metrics | `record_id` 文本，`local_date` 日期，`local_time` 时间，`weight_kg` 千克，`waist_cm` 厘米，`body_fat_pct` 百分比，`condition`、`source`、`notes` 文本 |
| Activity Log | `record_id` 文本，`local_date` 日期，`local_time` 时间，`kind`、`item` 文本，`duration_min` 分钟，`active_kcal` 热量数值，`steps` 整数，`resting_kcal` 热量数值，`vo2_max` 毫升每千克每分钟，`source`、`notes` 文本 |
| Daily Summary | `local_date` 日期，`food_count` 整数，`kcal` 热量数值，`protein_g`、`carbs_g`、`fat_g`、`fiber_g` 克数，`kcal_remaining`、`active_kcal` 热量数值，`activity_basis` 文本，`morning_weight_kg` 千克，`food_complete` 布尔值 |

每个 Settings 键和每个记录 ID 唯一。Daily Summary 每个本地日期一行。Body Metrics 的 `condition` 使用 `morning`、`evening`、`unknown`，测量细节写备注。Activity Log 的 `kind` 使用 `session`、`daily_total`、`sleep_note`。同日累计更新原有的 `daily_total` 行。

| 配置 | 键 |
| --- | --- |
| 架构 | `schema_version` 数值 1 |
| 表示方式 | `language`、`timezone`、`units` |
| 基础资料 | `adult_confirmed` 布尔值，`height_cm`、`age_years` 数值，`sex_for_energy_estimate` 文本 |
| 方向与目标 | `goal_type` 文本，`target_weight_kg`、`target_body_fat_pct`、`weekly_weight_change_kg` 数值 |
| 每日预算 | `energy_kcal`、`protein_g`、`carbs_g`、`fat_g`、`fiber_g`、`activity_kcal`、`steps` 数值 |
| 训练条件 | `training_constraints` 文本 |

可选键缺席或留空均表示未知。目标由用户确认后写入。当前配置不会生成历史目标快照。

## 公式

[存储模块](../prompts/70-storage.md) 包含 Daily Summary 的 B2:K2 公式。每个新增日期行按相对行号填充该公式块。表格采用适合自身区域设置的公式参数分隔符。

- B 列统计该日有效饮食记录。C 到 G 分别汇总单项营养值，当前列出现缺值时留空。L 列是由用户确认的饮食覆盖标记。修改该日记录后清空 L。
- H 列为当前目标减去已记录热量，减到负数代表超出。当前目标或合计缺失时留空。
- I 和 J 列优先用带活动热量数值的全日累计，否则显示已记录的训练活动热量和相应来源标记。全日累计与训练记录可以共存。
- K 列只对同日可比晨重求平均。计算 7 日平均或更长趋势时，未测日期留空。

## 本地文件

UTF-8 JSON 顶层 `schema_version` 为整数 1。`settings`、`food_log`、`body_metrics`、`activity_log` 是按上述字段命名的对象数组。`complete_food_dates` 是用户已确认饮食记录完整的日期字符串数组。未知值使用 JSON `null`。汇总由读取本地记录的 Agent 按上节规则计算，无须复制表格公式。

初始化、重试和更正均以目标文件的可读性、架构版本和稳定 ID 为依据。如果当前环境只能生成下载文件，保存后需要在下次对话重新提供该文件。JSON 中可能有健康信息，应保存在用户选定的位置。
