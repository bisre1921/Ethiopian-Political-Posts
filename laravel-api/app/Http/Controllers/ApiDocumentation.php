<?php

namespace App\Http\Controllers;

/**
 * @OA\Info(
 *     title="Ethiopian Political Posts API",
 *     version="1.0.0",
 *     description="REST API for collecting, classifying, and displaying Ethiopian political and election-related posts with bilingual (Amharic/English) classification system.",
 *     @OA\Contact(
 *         email="api@ethiopianposts.local",
 *         name="API Support"
 *     )
 * )
 * 
 * @OA\Server(
 *     url="http://localhost:8000",
 *     description="Local Development Server"
 * )
 * 
 * @OA\Tag(
 *     name="Posts",
 *     description="Operations for managing and retrieving political posts"
 * )
 * 
 * @OA\Tag(
 *     name="Health",
 *     description="API health and status endpoints"
 * )
 * 
 * @OA\Schema(
 *     schema="Post",
 *     type="object",
 *     title="Post",
 *     description="Ethiopian political post model",
 *     required={"id", "source_url", "content", "page_name", "post_date", "classification"},
 *     @OA\Property(property="id", type="integer", example=1),
 *     @OA\Property(property="source_url", type="string", example="https://facebook.com/post/123456"),
 *     @OA\Property(property="content", type="string", example="Ethiopian election campaign update - የኢትዮጵያ ምርጫ ዜና"),
 *     @OA\Property(property="media_url", type="string", nullable=true, example="https://example.com/media/image.jpg"),
 *     @OA\Property(property="page_name", type="string", example="Ethiopian News Network"),
 *     @OA\Property(property="post_date", type="string", format="date-time", example="2024-01-15 10:30:00"),
 *     @OA\Property(property="classification", type="string", enum={"information", "incident"}, example="information")
 * )
 * 
 * @OA\Schema(
 *     schema="SuccessResponse",
 *     type="object",
 *     @OA\Property(property="success", type="boolean", example=true),
 *     @OA\Property(property="count", type="integer", example=15),
 *     @OA\Property(property="data", type="array", @OA\Items(ref="#/components/schemas/Post"))
 * )
 * 
 * @OA\Schema(
 *     schema="ErrorResponse",
 *     type="object",
 *     @OA\Property(property="success", type="boolean", example=false),
 *     @OA\Property(property="message", type="string", example="Error message")
 * )
 */
class ApiDocumentation
{
    // This class is only for Swagger documentation
}
