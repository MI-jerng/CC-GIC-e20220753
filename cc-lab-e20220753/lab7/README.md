# Cloud Lab 7 Submission — API Gateway and DynamoDB

- **Student name: CHI Sav Moeng**
- **Student ID: e20220753**
- **Learner Lab user name:voclabs/user5619308=CHI_SAV_MOENG**
- **Date completed:17/12/2026**

---

## 1. DynamoDB table

I created the DynamoDB table `Fruits` with:

- **Partition key:** `Name` (String)
- **Sort key:** `Color` (String)
- **Read/write capacity mode:** On-demand

The composite key is required because two fruits can have the same name but different colors.

![Fruits table](images/01-dynamodb-table.png)

## 2. Table items

I used `populate_table.py` to insert three items: `Apple / Red / Sweet`, `Apple / Green / Sour`, and `Lemon / Yellow / Sour`.

![Items in the Fruits table](images/02-dynamodb-items.png)

## 3. REST API resources

I created a REST API named `FruitsAPI` with these resources and methods:

- `POST /fruit` - inserts a fruit into DynamoDB.
- `GET /fruit/{name}` - retrieves a fruit by name and color.

The API uses AWS service integrations, so no EC2 server or Lambda function is needed.

![API resources and methods](images/03-api-resources.png)

## 4. GET mapping template

The `GET /fruit/{name}` method uses the DynamoDB `GetItem` action. The mapping template creates the DynamoDB key from the API path and query parameters:

```json
{
  "TableName": "Fruits",
  "Key": {
    "Name": {
      "S": "$input.params('name')"
    },
    "Color": {
      "S": "$input.params('color')"
    }
  }
}
```

- `Name` comes from the `{name}` path parameter.
- `Color` comes from the `color` query string parameter.
- `TableName` is the DynamoDB table name.
- `Flavor` is not required in the key because it is a non-key attribute.

![GET mapping template](images/04-get-mapping-template.png)

## 5. POST /fruit

I sent a JSON POST request to add `Grapes` with color `Green` and flavor `Sour`. The `POST /fruit` integration returned HTTP 200 and DynamoDB added the item.

The POST mapping template obtained `name`, `color`, and `flavor` from the JSON request body and placed them into a DynamoDB `PutItem` request.

![POST request](images/05-post-request.png)

## 6. GET /fruit/{name}

I called `GET /fruit/Grapes?color=Green`. The mapping template formed the exact composite key and DynamoDB returned the matching item with status code 200.

![GET request](images/06-get-request.png)

## 7. Stage and Invoke URL

I deployed the API to stage `v1`. The stage's Invoke URL is:

`https://va1m5g9lbj.execute-api.us-east-1.amazonaws.com/v1`

The URL is the base URL for requests to `/fruit` and `/fruit/{name}`.

![Stage v1](images/07-stage.png)

## Scripts

- [populate_table.py](populate_table.py) creates the initial three items.
- [get_fruit.py](get_fruit.py) retrieves `Apple / Red`.
- [add_fruit.py](add_fruit.py) adds `Grapes / Green / Sour`, then retrieves it.


---

## Questions

1. `Apple / Red` and `Apple / Green` are two separate items. Why does DynamoDB accept two items with the same `Name`?

   DynamoDB identifies an item by the full primary key. The `Fruits` table uses `Name` as the partition key and `Color` as the sort key, so `Apple / Red` and `Apple / Green` have different primary keys. The `Name` value alone does not have to be unique.

2. Your API's `GET` method sends a `POST` request to DynamoDB. Explain why.

   This is the HTTP method used between API Gateway and the AWS DynamoDB service, not the method used by the browser or script to call API Gateway. DynamoDB operations use AWS service API requests, and API Gateway's AWS service integration must send that request with HTTP `POST`. The integration action in the mapping is `GetItem`.

3. What does a mapping template do? Use your GET template as the example: where does each value come from?

   A mapping template converts an API Gateway request into the request body expected by the DynamoDB API. In the GET template, `TableName` is set to `Fruits`; `Name.S` comes from the `{name}` path parameter, and `Color.S` comes from the `color` query-string parameter. It produces a DynamoDB `GetItem` key without a Lambda function.

4. What happened when you called `GET /fruit/Apple` **without** the `color` parameter? Why?

   The request did not include the sort-key value, so the generated DynamoDB key was incomplete: it contained `Name` but no valid `Color`. DynamoDB's `GetItem` operation requires the complete primary key, so it rejected the request with a validation error instead of returning both Apple items.

5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.

   - **Advantage:** It is fully managed and serverless, so there is no application server or Lambda code to deploy, scale, or monitor. API Gateway also handles the REST endpoint and DynamoDB handles storage.
   - **Limit:** The mapping and AWS integration are tightly coupled to DynamoDB request and response formats. Complex validation, transformations, business rules, and error handling are harder to implement and require more careful mapping-template and IAM configuration.

## Problems and how I solved them

- I replaced the API ID placeholder with the deployed API Gateway Invoke URL in both scripts.
- `add_fruit.py` prints the POST and GET responses as JSON for checking that the item was added and retrieved.

## Clean up

- [x] `FruitsAPI` deleted.
- [x] `Fruits` table deleted.
