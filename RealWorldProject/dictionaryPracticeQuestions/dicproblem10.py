#calculate sales by region

sales_details = [
    {
        "name":"shakthi",
        "region":"Bangalore",
        "sales":1000
    },
    {
        "name":"maya",
        "region":"Chennai",
        "sales":4000
    },
    {
        "name":"Rishav",
        "region":"Hulimav",
        "sales":3000
    }
]

result={}

for rec in sales_details:
    region = rec["region"]
    sales = rec["sales"]

    result[region]=result.get(region, 0)+sales

print(result)