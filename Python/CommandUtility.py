
import argparse
import requests


def download_file(url, local_filename):
    if local_filename is None:
        local_filename=url.split('/')[-1]

    with requests.get(url, stream= True) as r:
        r.raise_of_status()
        with open(local_filename , "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
            

             f.write(chunk)
    return local_filename

parser =argparse.ArgumentParser()

parser.add_argument("url" , help="Url to the file download")
parser.add_argument("-o","--output", type=str ,help="Name of the file", default=None)

args=parser.parse_args()

print (args.url)
print(args.output, type(args.output))
download_file(args.url,args.output)
