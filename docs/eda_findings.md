# Part-A:

# 

# EDA findings

## (a) Five-number summaries

|column|min|Q1|median|Q3|max|skew|
|-|-|-|-|-|-|-|
|order\_value\_inr|95|245.0000|311.0000|429.0000|8874|12.5940|
|delivery\_distance\_km|0.4000|2.4000|3.7000|5.4000|14.0000|1.0650|
|actual\_delivery\_min|13|39.0000|49.0000|59.0000|290|2.5990|
|restaurant\_rating|2.5000|3.7000|4.1000|4.4000|5.0000|-0.1370|

Most skewed: order\_value\_inr with skewness 12.5940 because a small number of very large orders stretch the right tail far above the median.



## (b) IQR outliers

|column|lower|upper|count|
|-|-|-|-|
|order\_value\_inr|-31.0000|705.0000|410|
|delivery\_distance\_km|-2.1000|9.9000|105|
|actual\_delivery\_min|9.0000|89.0000|105|
|restaurant\_rating|2.6500|5.4500|12|

## (c) Correlation with refund\_requested

|column|correlation|
|-|-|
|actual\_delivery\_min|0.3323|
|restaurant\_rating|-0.1200|
|order\_hour|0.0784|
|items\_count|0.0503|
|avg\_order\_value\_inr|0.0366|
|orders\_last\_90d|-0.0364|
|customer\_tenure\_days|-0.0175|
|delivery\_distance\_km|0.0161|
|promised\_eta\_min|0.0143|
|customer\_age|-0.0072|
|order\_value\_inr|0.0032|

## (d) Refund rates

|city\_tier|refund rate %|
|-|-|
|Metro|10.0530|
|Tier-2|13.0970|

|payment\_mode|refund rate %|
|-|-|
|Card|10.7670|
|Cash on Delivery|12.1040|
|UPI|10.0600|
|Wallet|11.3300|

|weather|refund rate %|
|-|-|
|Clear|9.7210|
|Rain|14.6750|



