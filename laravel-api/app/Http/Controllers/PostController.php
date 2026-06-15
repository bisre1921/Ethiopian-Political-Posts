<?php

namespace App\Http\Controllers;

use App\Models\Post;
use Illuminate\Http\Request;
use OpenApi\Attributes as OA;

class PostController extends Controller
{
    #[OA\Get(
        path: '/api/posts',
        summary: 'Get all posts or filter by classification',
        tags: ['Posts'],
        parameters: [
            new OA\Parameter(
                name: 'classification',
                in: 'query',
                required: false,
                schema: new OA\Schema(type: 'string', enum: ['information', 'incident'])
            )
        ],
        responses: [
            new OA\Response(
                response: 200,
                description: 'Successful operation',
                content: new OA\JsonContent(
                    properties: [
                        new OA\Property(property: 'success', type: 'boolean'),
                        new OA\Property(property: 'count', type: 'integer'),
                        new OA\Property(
                            property: 'data',
                            type: 'array',
                            items: new OA\Items(
                                properties: [
                                    new OA\Property(property: 'id', type: 'integer'),
                                    new OA\Property(property: 'source_url', type: 'string'),
                                    new OA\Property(property: 'content', type: 'string'),
                                    new OA\Property(property: 'media_url', type: 'string'),
                                    new OA\Property(property: 'page_name', type: 'string'),
                                    new OA\Property(property: 'post_date', type: 'string', format: 'date-time'),
                                    new OA\Property(property: 'classification', type: 'string', enum: ['information', 'incident'])
                                ]
                            )
                        )
                    ]
                )
            )
        ]
    )]
    public function index(Request $request)
    {
        try {
            $classification = $request->get('classification');
            
            $query = Post::orderBy('post_date', 'desc');
            
            if ($classification && !in_array($classification, ['information', 'incident'])) {
                return response()->json([
                    'success' => false,
                    'message' => 'Invalid classification filter',
                    'allowed_values' => ['information', 'incident']
                ], 422);
            }

            if ($classification) {
                $query->where('classification', $classification);
            }
            
            $posts = $query->get();
            
            return response()->json([
                'success' => true,
                'count' => $posts->count(),
                'data' => $posts
            ]);
            
        } catch (\Exception $e) {
            return response()->json([
                'success' => false,
                'message' => 'Error fetching posts'
            ], 500);
        }
    }

    #[OA\Get(
        path: '/api/posts/{id}',
        summary: 'Get a single post by ID',
        tags: ['Posts'],
        parameters: [
            new OA\Parameter(
                name: 'id',
                in: 'path',
                required: true,
                schema: new OA\Schema(type: 'integer')
            )
        ],
        responses: [
            new OA\Response(
                response: 200,
                description: 'Post found',
                content: new OA\JsonContent(
                    properties: [
                        new OA\Property(property: 'success', type: 'boolean'),
                        new OA\Property(
                            property: 'data',
                            type: 'object',
                            properties: [
                                new OA\Property(property: 'id', type: 'integer'),
                                new OA\Property(property: 'source_url', type: 'string'),
                                new OA\Property(property: 'content', type: 'string'),
                                new OA\Property(property: 'media_url', type: 'string'),
                                new OA\Property(property: 'page_name', type: 'string'),
                                new OA\Property(property: 'post_date', type: 'string', format: 'date-time'),
                                new OA\Property(property: 'classification', type: 'string', enum: ['information', 'incident'])
                            ]
                        )
                    ]
                )
            ),
            new OA\Response(
                response: 404,
                description: 'Post not found'
            )
        ]
    )]
    public function show($id)
    {
        try {
            $post = Post::find($id);
            
            if (!$post) {
                return response()->json([
                    'success' => false,
                    'message' => 'Post not found'
                ], 404);
            }
            
            return response()->json([
                'success' => true,
                'data' => $post
            ]);
            
        } catch (\Exception $e) {
            return response()->json([
                'success' => false,
                'message' => 'Error fetching post'
            ], 500);
        }
    }

    #[OA\Get(
        path: '/api/posts/stats',
        summary: 'Get posts statistics',
        tags: ['Posts'],
        responses: [
            new OA\Response(
                response: 200,
                description: 'Statistics retrieved successfully',
                content: new OA\JsonContent(
                    properties: [
                        new OA\Property(property: 'success', type: 'boolean'),
                        new OA\Property(
                            property: 'data',
                            type: 'object',
                            properties: [
                                new OA\Property(property: 'total', type: 'integer', example: 15),
                                new OA\Property(property: 'information', type: 'integer', example: 10),
                                new OA\Property(property: 'incident', type: 'integer', example: 5),
                                new OA\Property(property: 'latest_post', type: 'string', format: 'date-time'),
                                new OA\Property(property: 'oldest_post', type: 'string', format: 'date-time')
                            ]
                        )
                    ]
                )
            )
        ]
    )]
    public function stats()
    {
        try {
            $total = Post::count();
            $information = Post::where('classification', 'information')->count();
            $incident = Post::where('classification', 'incident')->count();
            $latest = Post::orderBy('created_at', 'desc')->first();
            $oldest = Post::orderBy('created_at', 'asc')->first();
            
            return response()->json([
                'success' => true,
                'data' => [
                    'total' => $total,
                    'information' => $information,
                    'incident' => $incident,
                    'latest_post' => $latest ? $latest->created_at : null,
                    'oldest_post' => $oldest ? $oldest->created_at : null
                ]
            ]);
            
        } catch (\Exception $e) {
            return response()->json([
                'success' => false,
                'message' => 'Error fetching statistics'
            ], 500);
        }
    }

    #[OA\Get(
        path: '/api/health',
        summary: 'API health check',
        tags: ['Health'],
        responses: [
            new OA\Response(
                response: 200,
                description: 'API is healthy',
                content: new OA\JsonContent(
                    properties: [
                        new OA\Property(property: 'status', type: 'string', example: 'healthy'),
                        new OA\Property(property: 'timestamp', type: 'string', format: 'date-time'),
                        new OA\Property(property: 'database', type: 'string', example: 'connected')
                    ]
                )
            )
        ]
    )]
    public function health()
    {
        try {
            // Test database connection
            Post::count();
            
            return response()->json([
                'status' => 'healthy',
                'timestamp' => now(),
                'database' => 'connected'
            ]);
            
        } catch (\Exception $e) {
            return response()->json([
                'status' => 'unhealthy',
                'timestamp' => now(),
                'database' => 'disconnected',
                'error' => $e->getMessage()
            ], 500);
        }
    }
}
