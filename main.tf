provider "aws" {
  region = "us-east-1"
}

resource "aws_instance" "my_ec2" {
  ami           = "ami-xxxxxxxxxxxxxxxx"            
  instance_type = "t3.micro"
  key_name      = "******" 
  tags = {
    Name = "tfec2"
  }
}
