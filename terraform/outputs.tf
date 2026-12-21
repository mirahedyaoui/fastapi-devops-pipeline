output "instance_id" {
  description = "ID of the EC2 instance"
  value       = aws_instance.fastapi_server.id
}

output "public_ip" {
  description = "Public IPv4 address of the FastAPI server"
  value       = aws_instance.fastapi_server.public_ip
}

output "ssh_command" {
  description = "SSH command to connect to the server"
  value       = "ssh -i \"fastapi-key.pem\" ubuntu@${aws_instance.fastapi_server.public_ip}"
}

output "api_health_url" {
  description = "Health check endpoint URL"
  value       = "http://${aws_instance.fastapi_server.public_ip}:8000/health"
}