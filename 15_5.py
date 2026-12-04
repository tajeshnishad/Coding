from pathlib import Path
path = Path("/Users/tajeshnishad/VS code/Coding/programming__.txt")
content = "I love programming.\n"
content += 'I Love creating new games.\n'
content += 'I also love working with data.'
path.write_text(content)
# path.write_text("-----I uploaded some data in programmming__ -----")