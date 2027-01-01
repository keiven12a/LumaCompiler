
from dataclasses import dataclass, field


# Base class for all AST nodes
class ASTNode:
    pass


# Represents a complete Luma program
@dataclass
class Program(ASTNode):
    declarations: list = field(default_factory=list)


# Represents a variable declaration
# Example: int age = 20;
@dataclass
class VariableDeclaration(ASTNode):
    variable_type: str
    name: str
    initializer: ASTNode = None


# Represents an assignment
# Example: age = 25;
@dataclass
class Assignment(ASTNode):
    name: str
    value: ASTNode


# Represents an integer, float, string, or boolean literal
@dataclass
class Literal(ASTNode):
    value: object


# Represents a variable reference
# Example: age
@dataclass
class Identifier(ASTNode):
    name: str


# Represents a binary expression
# Example: age + 10
@dataclass
class BinaryExpression(ASTNode):
    left: ASTNode
    operator: str
    right: ASTNode


# Represents a unary expression
# Example: -age or !is_student
@dataclass
class UnaryExpression(ASTNode):
    operator: str
    operand: ASTNode


# Represents a print statement
# Example: print(age);
@dataclass
class PrintStatement(ASTNode):
    expression: ASTNode

# Represents a block of statements
# Example: { print("Hello"); }
@dataclass
class Block(ASTNode):
    statements: list = field(default_factory=list)


# Represents an if/else statement
@dataclass
class IfStatement(ASTNode):
    condition: ASTNode
    then_branch: Block
    else_branch: Block = None


# Represents a while loop
@dataclass
class WhileStatement(ASTNode):
    condition: ASTNode
    body: Block