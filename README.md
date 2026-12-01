Python script that extracts Barack Obama speeches from the XML-files archived
at https://hdl.handle.net/10050/00-0000-0000-0003-C53B-4
and saves them as individual txt-files.

Usage:

```py
python obama.py PATH/TO/the_barack_obama_corpus_2010.xml
```

This will create the folder `PATH/TO/the_barack_obama_corpus_2010`,
then save each speech as an individual txt-file inside.

XML data format (source example: <https://hdl.handle.net/10050/00-0000-0000-0003-CEE5-F>):

```xml
<?xml version='1.0' encoding='utf-8'?>
<Speeches>
  <Speech Id="add_pub_25_12_10_rep">
    <Title>Weekly Address: The President and First Lady Extend Christmas Greeting and Urge Americans to Support the Troops and Their Families</Title>
    <Date>2010-12-25</Date>
    <Type>address</Type>
    <Audience>general</Audience>
    <Topics>
      <Topic>representation</Topic>
    </Topics>
    <Location>United States</Location>
    <Source>https://obamawhitehouse.archives.gov/the-press-office/</Source>
    <Content>...</Content>
  </Speech>
  <Speech>
    ...
  </Speech>
  <Speech>
    ...
  </Speech>
</Speeches>
```
