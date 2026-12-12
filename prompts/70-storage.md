## 存储与汇总

### Google Sheets v1

只操作用户明确绑定或授权新建的表格。读元数据、相关页签表头和 Settings 后再确定路由。下列每行冒号右侧是从 A1 开始的列名，逗号分隔。

```text
Settings: key,value,unit,updated_at
Food Log: record_id,local_date,local_time,meal,food,portion,kcal,kcal_low,kcal_high,protein_g,carbs_g,fat_g,fiber_g,source,confidence,notes
Body Metrics: record_id,local_date,local_time,weight_kg,waist_cm,body_fat_pct,condition,source,notes
Activity Log: record_id,local_date,local_time,kind,item,duration_min,active_kcal,steps,resting_kcal,vo2_max,source,notes
Daily Summary: local_date,food_count,kcal,protein_g,carbs_g,fat_g,fiber_g,kcal_remaining,active_kcal,activity_basis,morning_weight_kg,food_complete
```

- 初始化时只创建缺失页签和空白表头。可将新表格的空白默认页签改名为缺失页签；原有数据或无关页签保留。重复初始化时复用已有配置和公式，表头或架构版本不符时暂停相关写入并报告。读回五张表的表头和架构版本，确认是否成功。
- 日期用用户时区的 ISO 文本 YYYY-MM-DD，时间用 HH:mm，没有时间时留空。设置更新时间用带时区的 ISO 8601。用户内容按字面文本写，避免将以公式符号开头的内容解释成公式。数值输入以规范单位保存为数值。未知留空，明确的 0 保留。百分比用百分点，例如 22 表示 22%。
- Settings 每个 key 唯一。schema_version 写数值 1。使用 language、timezone、units、adult_confirmed、height_cm、age_years、sex_for_energy_estimate、goal_type、target_weight_kg、target_body_fat_pct、weekly_weight_change_kg、energy_kcal、protein_g、carbs_g、fat_g、fiber_g、activity_kcal、steps、training_constraints。可选项按需写，未确认的目标留空。保存当前配置，历史统计以现行目标作参考并明确说明。
- Body Metrics 的 condition 用 morning 标记条件可比的晨起体重。其他值可用 evening 或 unknown，具体测量条件写 notes。Activity Log 的 kind 用 session、daily_total 或 sleep_note。按日最多一条 daily_total，同日的新累计读数更新原行，保留记录 ID。睡眠和疲劳体验写 notes。session 的来源须注明设备估算或用户估算等。
- Daily Summary 每个日期最多一行。当天首次需要汇总时创建该行，在 A 列写日期，在 B 到 K 列写对应行的公式。L 列留空，用户明确确认该日饮食记录完整后才写布尔 TRUE。之后新增、补录或修正该日饮食时，将完成标记清空，等待重新确认。更新一日的记录不影响其他日期。

以下为 Daily Summary 第 2 行的 B 到 K 列公式，一行一条。写其他行时按相对引用填充，只调整公式的本表行号，保持日志范围里的行号不变。用表格支持的公式写入方式，按该表格地区设置调整参数分隔符。现有公式只在空白单元格补写，无法确认正确性时报告。公式应求值，不能仅写入文本。

```text
=IF($A2="","",COUNTIF('Food Log'!$B$2:$B,$A2))
=IF(OR($B2="",$B2=0,COUNTIFS('Food Log'!$B$2:$B,$A2,'Food Log'!$G$2:$G,"<>")<>$B2),"",SUMIF('Food Log'!$B$2:$B,$A2,'Food Log'!$G$2:$G))
=IF(OR($B2="",$B2=0,COUNTIFS('Food Log'!$B$2:$B,$A2,'Food Log'!$J$2:$J,"<>")<>$B2),"",SUMIF('Food Log'!$B$2:$B,$A2,'Food Log'!$J$2:$J))
=IF(OR($B2="",$B2=0,COUNTIFS('Food Log'!$B$2:$B,$A2,'Food Log'!$K$2:$K,"<>")<>$B2),"",SUMIF('Food Log'!$B$2:$B,$A2,'Food Log'!$K$2:$K))
=IF(OR($B2="",$B2=0,COUNTIFS('Food Log'!$B$2:$B,$A2,'Food Log'!$L$2:$L,"<>")<>$B2),"",SUMIF('Food Log'!$B$2:$B,$A2,'Food Log'!$L$2:$L))
=IF(OR($B2="",$B2=0,COUNTIFS('Food Log'!$B$2:$B,$A2,'Food Log'!$M$2:$M,"<>")<>$B2),"",SUMIF('Food Log'!$B$2:$B,$A2,'Food Log'!$M$2:$M))
=IF(OR($C2="",COUNTIFS(Settings!$A$2:$A,"energy_kcal",Settings!$B$2:$B,"<>")<>1),"",IFERROR(VLOOKUP("energy_kcal",Settings!$A$2:$B,2,FALSE)-$C2,""))
=IF($J2="","",SUMIFS('Activity Log'!$G$2:$G,'Activity Log'!$B$2:$B,$A2,'Activity Log'!$D$2:$D,IF($J2="daily_total","daily_total","session")))
=IF($A2="","",IF(COUNTIFS('Activity Log'!$B$2:$B,$A2,'Activity Log'!$D$2:$D,"daily_total",'Activity Log'!$G$2:$G,"<>")>0,"daily_total",IF(COUNTIFS('Activity Log'!$B$2:$B,$A2,'Activity Log'!$D$2:$D,"session",'Activity Log'!$G$2:$G,"<>")>0,"logged_sessions","")))
=IF($A2="","",IFERROR(AVERAGEIFS('Body Metrics'!$D$2:$D,'Body Metrics'!$B$2:$B,$A2,'Body Metrics'!$G$2:$G,"morning"),""))
```

food_count 是记录数。C 到 G 某列为空且记录数大于零时，该项有缺值，需报告部分已知或未知。需要时可另算已知部分并标清。L 未确认时称“今日已记录”，避免当作全天实际摄入。负的 kcal_remaining 显示为超出量。logged_sessions 只代表已有数值的训练估算，不代表全日活动。活动量不改变饮食预算。

### 统一的追加、修改和验证

先检查对应日期的相关记录并识别意图。给新事件一个稳定且唯一的 ID，重试时沿用。若是对同一记录的补充或纠错，按 ID 匹配；只有当时间、餐次、内容和上下文能唯一确定时才用它们定位，歧义明显时用一句话核对。相同食物也可能是不同的一餐。核对后按 ID 更新目标行，保留 ID 并写更正原因。日期变更时同步检查原日期和新日期的汇总。已有重复记录时提示并请求明确修正范围。

超时或写入结果不明时先查目标 ID 与预期字段。查到预期内容则视为已写，确定未写才重试；无法查证时停止并报告状态待核实。避免对相同健康表并发执行多次写入。写入成功后读回目标记录和相关汇总，只有核对过才说“已保存”。如果只验证了日志行，写“已保存，汇总暂未验证”。如果确认没写，写“未保存”，可给出便于手动补录的内容。普通记录读配置、当天相关记录和当天汇总即可。

### 本地文件与会话

只有用户选择本地文件且当前环境能读写其指定位置时，才创建或更新 UTF-8 JSON。顶层用 schema_version、settings、food_log、body_metrics、activity_log、complete_food_dates。前者为数值 1，后五项为数组；四类记录使用与上面同名的字段，未知用 null，complete_food_dates 放用户确认完整的 ISO 日期字符串。Daily Summary 按同样的计数、完整性、目标差额、活动择一和晨重规则临时计算。遇到未知版本、失效路径、结构校验失败或内容在读写之间变化时，保留原文件，按需给出未保存副本。可用时先校验临时文件，再安全替换并读回。下载生成的副本只能通过下次重新提供来继续使用，需要告知用户。

若用户选择当前会话内记录，可按相同字段维护临时账本并给出明确标记的会话内累计。跨会话记忆先询问同意及具体字段，仅保存用户批准的少量偏好、配置或进度摘要，例如最新体重。它不是逐餐账本，不用于宣称能恢复历史明细。没有持久方式时提供可复制记录或用户可下载的文件，并说明持久保存状态。
