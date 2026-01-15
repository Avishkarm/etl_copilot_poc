class SchemaValidator:
    def validate(self, plan):
        plan.dict()  # pydantic validation
