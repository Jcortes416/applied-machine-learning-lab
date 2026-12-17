# Review analysis design sketch

**School AI ? Jessie Cortes**

The project proposed a pipeline that cleans a review, classifies its sentiment, then routes negative reviews to topic modeling and insight extraction. The archive includes an orchestration class and separate interfaces for preprocessing, sentiment, topics, and insights. The component methods were placeholders, so this entry presents the design and division of responsibilities.

`Review ? preprocessing ? sentiment ? topics and insights for negative reviews`

The next test would use labeled sample reviews to check classification and verify that each generated insight points to a review excerpt.
