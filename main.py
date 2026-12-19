import argparse,math,re
from collections import Counter
from pathlib import Path


def tokens(text): return re.findall(r'[a-z0-9]+',text.lower())


class Search:
    def __init__(self,documents):
        self.counts={name:Counter(tokens(text)) for name,text in documents.items()}
        self.df=Counter(word for counts in self.counts.values() for word in counts)
        self.n=len(documents)
        self.vectors={name:self.vector(counts) for name,counts in self.counts.items()}
    def vector(self,counts):
        return {word:(1+math.log(count))* (math.log((self.n+1)/(self.df[word]+1))+1) for word,count in counts.items() if word in self.df}
    def search(self,query,limit=5):
        q=self.vector(Counter(tokens(query))); norm=lambda v:math.sqrt(sum(x*x for x in v.values())); qnorm=norm(q)
        if not qnorm: return []
        results=[]
        for name,v in self.vectors.items():
            dot=sum(weight*v.get(word,0) for word,weight in q.items())
            if dot: results.append((name,dot/(qnorm*norm(v))))
        return sorted(results,key=lambda r:(-r[1],r[0]))[:limit]


def load(folder):
    folder=Path(folder)
    return {p.relative_to(folder).as_posix():p.read_text(encoding='utf-8') for p in folder.rglob('*') if p.is_file() and p.suffix.lower() in ('.txt','.md')}


if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('query'); p.add_argument('--folder',default='documents'); p.add_argument('--limit',type=int,default=5); args=p.parse_args()
    if args.limit<1: p.error('Limit must be positive')
    docs=load(args.folder); print(f'Indexed {len(docs)} documents')
    results=Search(docs).search(args.query,args.limit)
    for name,score in results: print(f'{score:.3f}  {name}')
    if not results: print('No matches')
