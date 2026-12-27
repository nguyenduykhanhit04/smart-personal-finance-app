package com.example.financebackend.controller;

import com.example.financebackend.dto.YoloDetectionDTO;
import com.example.financebackend.dto.request.AiProductClassifyRequest;
import com.example.financebackend.dto.response.AiProductResponse;
import com.example.financebackend.dto.response.ApiResponse;
import com.example.financebackend.exception.ResourceNotFoundException;
import com.example.financebackend.model.AiProductLog;
import com.example.financebackend.model.Category;
import com.example.financebackend.service.CategoryService;
import com.example.financebackend.service.ai.AiProductService;
import com.example.financebackend.service.ai.ProductClassifierService;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.http.ResponseEntity;

import java.util.List;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.anyInt;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

@ExtendWith(MockitoExtension.class)
class AiProductControllerTest {

    @Mock
    private ProductClassifierService productClassifierService;

    @Mock
    private AiProductService aiProductService;

    @Mock
    private CategoryService categoryService;

    private AiProductController controller;

    @BeforeEach
    void setUp() {
        controller = new AiProductController(
                productClassifierService,
                aiProductService,
                categoryService,
                new ObjectMapper()
        );
    }

    @Test
    void classifyProduct_mapsModelCategoryIdToKeywordAndResolvesActualDbCategoryId() {
        // Model trained on legacy IDs returns 3 (shopping), while MySQL stores "Mua sắm" at id=14
        YoloDetectionDTO detection = new YoloDetectionDTO();
        detection.setClassName("cosmetic");
        detection.setConfidence(0.92);
        AiProductClassifyRequest request = new AiProductClassifyRequest();
        request.setUserId(3);
        request.setDetections(List.of(detection));

        Category shoppingCategory = Category.builder()
                .categoryId(14)
                .categoryName("Mua sắm")
                .categoryType("expense")
                .build();

        AiProductLog savedLog = new AiProductLog();
        savedLog.setAiProductLogId(99);

        when(productClassifierService.classify(request.getDetections())).thenReturn(3);
        when(categoryService.findCategoryByKeyword(3, "shopping")).thenReturn(shoppingCategory);
        when(aiProductService.saveLog(eq(3), anyString(), eq(14))).thenReturn(savedLog);

        ResponseEntity<ApiResponse<AiProductResponse>> response = controller.classifyProduct(request);

        assertNotNull(response.getBody());
        assertTrue(response.getBody().isSuccess());
        assertNotNull(response.getBody().getData());
        assertEquals(14, response.getBody().getData().getSuggestedCategoryId());
        assertEquals("Mua sắm", response.getBody().getData().getSuggestedCategoryName());
        assertEquals(99, response.getBody().getData().getAiProductLogId());

        verify(categoryService).findCategoryByKeyword(3, "shopping");
        verify(aiProductService).saveLog(eq(3), anyString(), eq(14));
    }

    @Test
    void classifyProduct_whenNoCategoryFound_throwsResourceNotFoundException() {
        YoloDetectionDTO detection = new YoloDetectionDTO();
        detection.setClassName("cosmetic");
        detection.setConfidence(0.85);
        AiProductClassifyRequest request = new AiProductClassifyRequest();
        request.setUserId(3);
        request.setDetections(List.of(detection));

        when(productClassifierService.classify(request.getDetections())).thenReturn(3);
        when(categoryService.findCategoryByKeyword(anyInt(), anyString())).thenReturn(null);

        assertThrows(ResourceNotFoundException.class, () -> controller.classifyProduct(request));
    }
}
