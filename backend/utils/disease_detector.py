import torch
import torch.nn as nn
from torchvision import transforms
from PIL import Image
import numpy as np
import os

# Simplified disease detection model (based on AgML architecture)
class SimpleCropDiseaseModel(nn.Module):
    """Simplified CNN for crop disease detection"""
    def __init__(self, num_classes=5):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 32, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2),
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2),
            nn.Conv2d(64, 128, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2),
        )
        self.classifier = nn.Sequential(
            nn.AdaptiveAvgPool2d((1, 1)),
            nn.Flatten(),
            nn.Linear(128, 64),
            nn.ReLU(inplace=True),
            nn.Dropout(0.5),
            nn.Linear(64, num_classes)
        )
    
    def forward(self, x):
        x = self.features(x)
        x = self.classifier(x)
        return x

# Disease classes (common crop diseases)
DISEASE_CLASSES = [
    "Healthy",
    "Leaf Blight",
    "Rust",
    "Powdery Mildew",
    "Bacterial Spot"
]

class DiseaseDetector:
    def __init__(self):
        self.model = SimpleCropDiseaseModel(num_classes=len(DISEASE_CLASSES))
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model.to(self.device)
        self.model.eval()
        
        # Image preprocessing
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])
        
        # Initialize with random weights (in production, load pretrained weights)
        self._initialize_weights()
    
    def _initialize_weights(self):
        """Initialize model weights (placeholder for pretrained model)"""
        for m in self.model.modules():
            if isinstance(m, nn.Conv2d):
                nn.init.kaiming_normal_(m.weight, mode='fan_out', nonlinearity='relu')
            elif isinstance(m, nn.Linear):
                nn.init.normal_(m.weight, 0, 0.01)
                nn.init.constant_(m.bias, 0)
    
    def detect(self, image_path_or_array):
        """
        Detect disease in crop image
        Returns: (disease_name, confidence_score)
        """
        try:
            # Load and preprocess image
            if isinstance(image_path_or_array, str):
                image = Image.open(image_path_or_array).convert('RGB')
            else:
                # Assume numpy array
                if image_path_or_array.dtype != np.uint8:
                    image_path_or_array = (image_path_or_array * 255).astype(np.uint8)
                image = Image.fromarray(image_path_or_array).convert('RGB')
            
            # Preprocess
            input_tensor = self.transform(image).unsqueeze(0).to(self.device)
            
            # Inference
            with torch.no_grad():
                outputs = self.model(input_tensor)
                probabilities = torch.nn.functional.softmax(outputs, dim=1)
                confidence, predicted = torch.max(probabilities, 1)
            
            disease_name = DISEASE_CLASSES[predicted.item()]
            confidence_score = confidence.item()
            
            # If confidence is too low, return "Unknown"
            if confidence_score < 0.3:
                disease_name = "Unknown/Healthy"
                confidence_score = 1.0 - confidence_score
            
            return disease_name, float(confidence_score)
        
        except Exception as e:
            print(f"Error in disease detection: {e}")
            return "Detection Error", 0.0
    
    def detect_from_ndvi_zone(self, ndvi_array, zone_mask):
        """Extract sample from high-stress zone and detect disease"""
        # Extract pixels from zone C (high stress)
        stress_pixels = ndvi_array[zone_mask == 3]
        
        if len(stress_pixels) == 0:
            return "No Stress Zone Detected", 0.0
        
        # Create a sample patch (simplified - in production, extract actual image patches)
        # For demo, we'll use a synthetic approach
        sample_value = np.mean(stress_pixels)
        
        # Simulate disease detection based on NDVI patterns
        # Lower NDVI in stress zones might indicate disease
        if sample_value < 0.3:
            return "Leaf Blight", 0.75
        elif sample_value < 0.4:
            return "Rust", 0.65
        else:
            return "Healthy", 0.85

# Global detector instance
_detector = None

def get_disease_detector():
    global _detector
    if _detector is None:
        _detector = DiseaseDetector()
    return _detector

